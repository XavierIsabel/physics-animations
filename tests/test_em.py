import numpy as np
import pytest
from shared import theme


def test_depth_opacity_clamps():
    assert theme.depth_opacity(-100) == pytest.approx(theme.depth_opacity(-3.0))
    assert theme.depth_opacity(100) == pytest.approx(theme.depth_opacity(3.0))


def test_depth_opacity_monotonic():
    assert theme.depth_opacity(-3.0) < theme.depth_opacity(3.0)
    assert theme.depth_opacity(3.0) == pytest.approx(1.0)


from manim import ThreeDAxes
from shared.em import EMWave


def test_emwave_field_point_shapes_and_transverse():
    axes = ThreeDAxes()
    wave = EMWave(axes, amplitude=2.0, k=1.0)
    p_e = wave.field_point(0.0, 0.0, which="E")
    p_b = wave.field_point(0.0, 0.0, which="B")
    assert p_e.shape == (3,)
    # At s=0, phase=0: sin(0)=0 -> both fields sit on the propagation axis.
    np.testing.assert_allclose(p_e, axes.c2p(0, 0, 0), atol=1e-9)
    # Quarter wavelength along the propagation axis x (k=1): E peaks along z
    # (vertical), B peaks along y (depth); both stay at longitudinal position sq.
    sq = np.pi / 2
    p_e = wave.field_point(sq, 0.0, which="E")
    p_b = wave.field_point(sq, 0.0, which="B")
    assert abs((p_e - axes.c2p(sq, 0, 0))[2]) > 0.5   # E displaced in z (vertical)
    assert abs((p_b - axes.c2p(sq, 0, 0))[1]) > 0.5   # B displaced in y (depth)


from manim import NumberPlane
from shared import optics
from shared.em import CovarianceCloud


def test_covariance_cloud_counts_and_ellipse():
    plane = NumberPlane()
    J = optics.jones_to_coherence(np.array([1.0, 1.0j], dtype=complex) / np.sqrt(2))
    cloud = CovarianceCloud.from_coherence(plane, J, n=250)
    assert len(cloud.scatter) == 250
    assert cloud.ellipse is not None


def test_covariance_cloud_linear_ellipse_is_thin():
    plane = NumberPlane()
    J = optics.jones_to_coherence(np.array([1.0, 0.0], dtype=complex))
    cloud = CovarianceCloud.from_coherence(plane, J, n=100)
    # Ellipse bounding box should be much wider than tall for horizontal linear.
    w = cloud.ellipse.width
    h = cloud.ellipse.height
    assert w > 5 * max(h, 1e-6)


from shared.em import PoincareSphere


def test_stokes_to_point_h_polarization_on_equator_s1():
    S = np.array([1, 1, 0, 0])
    p = PoincareSphere.stokes_to_point(S, radius=2.0)
    np.testing.assert_allclose(p, [2, 0, 0], atol=1e-9)


def test_stokes_to_point_circular_on_pole():
    S = np.array([1, 0, 0, -1])
    p = PoincareSphere.stokes_to_point(S, radius=2.0)
    np.testing.assert_allclose(p, [0, 0, -2], atol=1e-9)


def test_add_state_unpolarized_at_center():
    sph = PoincareSphere(radius=2.0)
    J = np.eye(2, dtype=complex) * 0.5
    dot = sph.add_state(J, color=None)
    np.testing.assert_allclose(dot.get_center(), [0, 0, 0], atol=1e-9)


def test_add_state_partial_polarization_radius():
    sph = PoincareSphere(radius=2.0)
    J = np.diag([0.75, 0.25]).astype(complex)  # P=0.5, S=[1, 0.5, 0, 0]
    dot = sph.add_state(J, color=None)
    # P·radius = 0.5·2.0 = 1.0 along the s1 axis
    np.testing.assert_allclose(dot.get_center(), [1.0, 0, 0], atol=1e-9)


from shared.em import TwoBeamInterference


def test_interference_visibility_parallel_vs_orthogonal():
    parallel = TwoBeamInterference(angle1=0.0, angle2=0.0)
    orthogonal = TwoBeamInterference(angle1=0.0, angle2=np.pi / 2)
    assert parallel.visibility == pytest.approx(1.0)
    assert orthogonal.visibility == pytest.approx(0.0, abs=1e-9)


def test_interference_set_angles_updates_visibility():
    tbi = TwoBeamInterference(angle1=0.0, angle2=0.0)
    tbi.set_angles(0.0, np.pi / 3)
    assert tbi.visibility == pytest.approx(np.cos(np.pi / 3))


def test_interference_visibility_is_cos_not_cos_squared():
    # The interference term carries the vector overlap e1.e2 = cos(D), so the
    # fringe visibility is |cos(D)|. cos^2(D) is Malus' law for analyzer
    # transmission -- a different quantity that happens to agree at D = 0 and
    # D = 90 deg, which is why a cos^2 bug survived here: the only two angles
    # ever drawn on screen are exactly those two.
    for d in (np.pi / 6, np.pi / 4, np.pi / 3):
        tbi = TwoBeamInterference(angle1=0.0, angle2=d)
        assert abs(tbi.visibility) == pytest.approx(abs(np.cos(d)))
        assert abs(tbi.visibility) != pytest.approx(np.cos(d) ** 2)


def test_interference_fringes_invert_past_ninety_degrees():
    # Beyond 90 deg the overlap goes negative: fringes invert, not just fade.
    tbi = TwoBeamInterference(angle1=0.0, angle2=2 * np.pi / 3)
    assert tbi.visibility < 0


from shared.em import MatrixField


def test_matrixfield_default_entries_match_convention():
    # Pins the J[i,j] = <E_i E_j*> convention (conjugate on the SECOND index)
    # in MatrixField's default entries_tex, so a future edit can't silently
    # regress it back to <E_x^* E_y>-style ordering.
    mf = MatrixField()
    entries = mf.matrix.get_entries()
    tex = [e.get_tex_string() for e in entries]
    assert len(tex) == 4
    off_diag = [tex[1], tex[2]]  # [0,1] and [1,0] entries
    assert r"E_x E_y^*" in off_diag[0]
    assert r"E_y E_x^*" in off_diag[1]
    # Explicitly rule out the conjugate-on-first-index convention.
    assert r"E_x^* E_y" not in off_diag[0]
    assert r"E_y^* E_x" not in off_diag[1]
