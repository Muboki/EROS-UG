# EROS Uganda — CSC8202 starter

This AI-assisted scaffold contains fictional roads, roles, incidents and travel times for a Kampala flood exercise. The team should review these assumptions, follow course guidance on AI use and record its own work. The starter reads a graph. The assessed routing, dispatch, planning and experiments are still to be implemented.

## First run in VS Code on Windows

Open the folder containing main.py. In a PowerShell terminal run these commands with Python 3 installed.

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

Use python instead of py if that is your installed launcher. Only the standard library is required. The sample has nine locations, ten two-way roads and three graph tests.

## First handover

- Emma owns roads.csv and locations.csv. Trace the two possible routes by hand, then implement find_shortest_path(graph, start, end) in src/shortest_path.py using a minimum heap, best times and predecessors. Stop when the destination is settled. Reconstruct the route from predecessors.
- Roy owns incidents.csv and resources.csv. Start dispatch at minute 2 so both reports are waiting. Test which report wins, what happens if it is unreachable and how to prevent a duplicate reservation.
- Gabriel owns stops.csv. Use the van at L006, visit each listed shelter and return to L006. Compare the six orders, then test concurrent requests on the same graph snapshot.

Agree on a result dictionary containing status, route and travel_time in minutes. For an unreachable destination use "unreachable", an empty list and None. Treat unknown IDs as input errors. Keep a road version with each batch when integrating.

| Emma's manual check from L001 to L003 | Expected result |
|---|---|
| All roads open | L001 to L002 to L003 in 9 minutes |
| Close R002 | L001 to L004 to L003 in 12 minutes |
| Close R002 and R004 | Unreachable |

Add routing tests for these cases once the function exists. The included tests only check graph construction and closures.

## First shared commit

Create an empty private repository named EROS-Uganda on GitHub. Leave README, licence and gitignore options unselected. From this folder, replace YOUR-USERNAME below with the account that owns the repository.

~~~powershell
git init -b main
git add .gitignore README.md main.py src data tests documentation
git status
git commit -m "Set up EROS starter with synthetic road data and graph checks"
git remote add origin https://github.com/YOUR-USERNAME/EROS-Uganda.git
git push -u origin main
~~~

Invite Roy and Gabriel through the repository settings. Each member should use their own account, clone the repository and record their evidence in documentation/contributions.csv. Keep the repository private during the exam and arrange examiner access if submitting a link.
