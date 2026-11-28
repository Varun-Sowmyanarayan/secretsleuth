from pathlib import Path

folder=Path("practice_folder")
folder.mkdir(exist_ok=True)

#all secrets below are fake, and they are split with + so that github doesn't flag this file
fake_aws_key="AKIA" + "FAKEEXAMPLE12345"
fake_db_password="SuperSecret" + "123!"
fake_token="ghp_" + "FAKE" *9

files={
    "config.py": f'AWS_ACCESS_KEY = "{fake_aws_key}"\nREGION = "eu-west-1"\n',
    "settings.env": f"DB_HOST=localhost\nDB_PASSWORD={fake_db_password}\n",
    "deploy.sh": f'#!/bin/bash\nexport GITHUB_TOKEN="{fake_token}"\necho "Deploying..."\n',
    "test_login.py": 'password = "changeme"  # dummy value used only in tests\n',
    "notes.txt": "Remember to buy coffee and update the README.\n",
}

for name, text in files.items():
    (folder / name).write_text(text)

print(f"Created {len(files)} practice files in {folder}/")


