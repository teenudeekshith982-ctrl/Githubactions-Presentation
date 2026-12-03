Title - GitHub Actions: Many Versions, Many Platforms 

A team maintains a small command-line tool. Users run it on different language versions and on different operating systems, so the team must prove that every change works everywhere before it is merged. 

 

Take Python as an example (you can use another language). The tool must work on Python 3.10, 3.11 and 3.12, on both Linux and Windows. That is 6 combinations, for example "Linux with 3.11" and "Windows with 3.12". 

 
 

Today the team has three separate workflows: lint, test and package. Each one repeats the same setup steps (install the language, install the dependencies). Tests are run one combination after another, so a run takes very long, and when one combination fails, the others are never tried, so nobody sees the full picture. 

 
 

On every pull request and every push to main, run the tests on all the combinations. Run them at the same time, not one after another. 

Each combination must give its own result. If "Windows with 3.11" fails, the other five must still run and report, so the team can see exactly which ones failed. 

One combination is known not to work and must not be tested: Python 3.10 on Windows. 

A new language version, Python 3.13, is coming. Test it on Linux only. It is allowed to fail, and a failure there must not block a merge. 

The setup steps (install the language, install the dependencies) are copied into the lint, test and package workflows. Write them in one place and use that one place from all three. 

A change that only touches documentation (for example the README) should not start the pipeline. If a new commit is pushed to a branch while the pipeline for the previous commit is still running, the old run should stop. 

The branch protection rule should need just one check to allow a merge. It must not list every combination, so adding or removing a combination later does not need a change to the rule. 

Also run the pipeline automatically every Monday morning, even if nobody pushed anything, to catch problems caused by new releases of the tool's dependencies. 

After a run, the test report of each combination should be available to open, so a failure can be looked at without rerunning. 

 
 

Note: Use GitHub-hosted runners for this task, because you need both Linux and Windows. No server is needed. 

 
 

Ground rules: 

Focus on the pipeline. The application can be tiny. 

Use free resources only. 

Keep all code in Git, with no secrets in code or logs. 

Use a public repository. 

Add a short README with a flow diagram. 

 