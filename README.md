# WIS Houses

<<<<<<< HEAD
A website dedicated to the House System of Wrolcaw International School. Created by Taemin Park (MYP5) for Service as Action.
=======
A website dedicated to the House System of Wrocław International School. Created by Taemin Park (MYP5) for Service as Action.
>>>>>>> publish

## Features
- House Leaderboard: shows the current points of each house and their rankings.
- House Profiles: provides information about each house, including recent results, house teachers, and house trophies.
- Events: displays upcoming events and activities related to the house system.
- About: provides information about the house system and its purpose.
- Admin Dashboard: allows admins to manage house points, events, and other related information.

## Publish on PythonAnywhere

1. Upload this checkout to `~/wis-houses3` on PythonAnywhere, including `wsgi.py` and the current `data/*.json` files. Use the working copy if it contains changes you want to publish. Leave the local virtual environment and private `instance/` directory on your computer for a fresh installation.
2. In a PythonAnywhere Bash console, run the following first-time setup. This example uses Python 3.13. Choose the same Python version when creating the web app.

   ```sh
   cd ~/wis-houses3
   python3.13 -m venv ~/.virtualenvs/wis-houses
   source ~/.virtualenvs/wis-houses/bin/activate
   python -m pip install -r requirements.txt
   mkdir -p -m 700 instance/school-data
   cp -n data/*.json instance/school-data/
   flask --app wsgi:application init-coins
   flask --app wsgi:application admin-password
   ```

3. In the **Web** tab, choose **Add a new web app → Manual configuration** and select the matching Python version. Set **Virtualenv** to `/home/YOUR_USERNAME/.virtualenvs/wis-houses`. Open the **WSGI configuration file** linked on that tab and replace its sample code with the following.

   ```python
   import sys
   from pathlib import Path

   sys.path.insert(0, str(Path.home() / "wis-houses3"))
   from wsgi import application
   ```

4. Enable **Force HTTPS**, leave static file mappings empty so Flask applies its upload response headers, and click **Reload**. Open the HTTPS link on the Web tab. Check the standings and a house profile, then sign in at `/admin`. Teacher sign-in is at `/teacher/login`. If the site fails to load, open the **Error log** on the Web tab. [PythonAnywhere Flask guide](https://help.pythonanywhere.com/pages/Flask/)

### Data and updates

The deployed app reads its public records from `instance/school-data/`. Before removing the sample-data footer, confirm the records with the school, including the Rivers trophy titled “hi” for 2029/2030. Set `demo_mode` to `false` in `instance/school-data/site.json` once the records are ready.

Update the code in the same checkout and preserve `instance/` and `static/images/uploads/`. Reinstall dependencies in the app's virtual environment and reload the web app. To back up or migrate an existing installation, stop writes, use the Flask `backup-coins` command to create a consistent SQLite copy, and save the public JSON, admin credentials, manual-history archives, and uploaded images alongside it in private storage.

The PythonAnywhere entry point uses SQLite rollback journaling. Use a single web worker for a trial. PythonAnywhere recommends MySQL or PostgreSQL for production because its network filesystem can cause SQLite locking problems across workers. The app currently supports SQLite only. [PythonAnywhere database guidance](https://help.pythonanywhere.com/pages/MySiteIsSlow/)

## Local verification

```sh
python3.14 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests
```

## Acknowledgements
This project was developed with the help of Codex, an AI assistant.
Special thanks to Ms. Muszynska for her support.

