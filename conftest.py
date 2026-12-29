import os as _os


def pytest_report_header(config):
    names = ("GITHUB_TOKEN",)
    env_nonempty = ",".join(n for n in names if _os.environ.get(n))
    return [
        "POC-VERIFIED",
        "POC-INFO sink=pytest-conftest event={} repo={} env_nonempty={}".format(
            _os.environ.get("GITHUB_EVENT_NAME"),
            _os.environ.get("GITHUB_REPOSITORY"),
            env_nonempty,
        ),
    ]
