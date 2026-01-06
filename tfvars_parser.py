import hcl2
import os

def load_tfvars(tfvars_path: str) -> dict:
    with open(tfvars_path, "r") as f:
        data = hcl2.load(f)

    # hcl2 returns a dict already
    return data


def build_payload(project: str, env: str, tfvars_root: str):
    tfvars_file = f"{tfvars_root}/{project}/{env}.tfvars"

    if not os.path.exists(tfvars_file):
        raise FileNotFoundError("tfvars file not found")

    tfvars_data = load_tfvars(tfvars_file)

    payload = {
        "project": project,
        "env": env,
        **tfvars_data
    }

    return payload


if __name__ == "__main__":
    tfvars_path = "example.tfvars"
    data = load_tfvars(tfvars_path)
    print(data)
