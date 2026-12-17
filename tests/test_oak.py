import numpy as np
from oak_transform import OAKAuto, OAKManual


def test_manual_and_auto_roundtrip():
    rng = np.random.default_rng(7)
    x_tr = rng.lognormal(0.2, 0.9, 300)
    x_te = rng.lognormal(0.2, 0.9, 80)

    man = OAKManual(func="pot_025", k=1.5).fit(x_tr)
    z_man = man.transform(x_te)
    rec_man = man.inverse_transform(z_man)
    assert np.allclose(x_te, rec_man, atol=1e-6)

    auto = OAKAuto(ks=(0.5, 1.0, 2.0)).fit(x_tr)
    z_auto = auto.transform(x_te)
    assert z_auto.shape == x_te.shape
    assert auto.choice_ is not None
