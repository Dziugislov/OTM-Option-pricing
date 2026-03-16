import numpy as np


def _signed_power(x, p):
    """
    Real-valued signed power:
    sign(x) * |x|**p

    I use this for the put-side implementation so the left-tail
    formula stays real-valued in code.
    """
    x = np.asarray(x, dtype=float)
    return np.sign(x) * (np.abs(x) ** p)


def taleb_call_from_anchor(K, K1, C1, S0, alpha):
    """
    Taleb Result 2 / Eq. (27.6) style call pricing:
        C(K) = ((K - S0) / (K1 - S0))**(1 - alpha) * C(K1)

    Inputs
    ------
    K     : target strike or array of strikes
    K1    : anchor strike
    C1    : observed / chosen anchor call price C(K1)
    S0    : current spot
    alpha : tail exponent, alpha > 1
    """
    if alpha <= 1:
        raise ValueError("alpha must be > 1")
    if K1 <= S0:
        raise ValueError("For calls, anchor strike K1 should be above spot S0")

    K = np.asarray(K, dtype=float)
    if np.any(K <= S0):
        raise ValueError("For calls, strikes K should be above spot S0")

    return ((K - S0) / (K1 - S0)) ** (1 - alpha) * C1


def taleb_put_from_anchor(K, K1, P1, S0, alpha):
    """
    Taleb Result 3 / Eq. (27.7) style put pricing.

    Book formula transcribed as:
        P(K) = P(K1) * [ A(K) / A(K1) ]

    with
        A(K) = (K - S0)^(1-alpha) - S0^(1-alpha) * ((alpha - 1)K + S0)

    For the left tail, I evaluate (K - S0)^(1-alpha) with a signed-power helper
    so the computation stays real-valued.
    """
    if alpha <= 1:
        raise ValueError("alpha must be > 1")
    if K1 >= S0:
        raise ValueError("For puts, anchor strike K1 should be below spot S0")

    K = np.asarray(K, dtype=float)
    if np.any(K >= S0):
        raise ValueError("For puts, strikes K should be below spot S0")

    def A(x):
        return _signed_power(x - S0, 1 - alpha) - (S0 ** (1 - alpha)) * (((alpha - 1) * x) + S0)

    return P1 * A(K) / A(K1)