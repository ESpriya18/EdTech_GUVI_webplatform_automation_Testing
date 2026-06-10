
import pytest

@pytest.mark.logout
@pytest.mark.skip(
    reason="Logout requires authenticated session. Public GUVI login protected by reCAPTCHA."
)
def test_logout():
    pass