# ============================================================================
# DEXTERITY ROBOT TESTS
# ============================================================================
#
# Run this robot test stand-alone:
#
#  $ bin/test -s conasems.redacao -t test_marcacao.robot --all
#
# Run this robot test with robot server (which is faster):
#
# 1) Start robot server:
#
# $ bin/robot-server --reload-path src conasems.redacao.testing.CONASEMS_REDACAO_ACCEPTANCE_TESTING
#
# 2) Run robot tests:
#
# $ bin/robot /src/conasems/redacao/tests/robot/test_marcacao.robot
#
# See the http://docs.plone.org for further details (search for robot
# framework).
#
# ============================================================================

*** Settings *****************************************************************

Resource  plone/app/robotframework/selenium.robot
Resource  plone/app/robotframework/keywords.robot

Library  Remote  ${PLONE_URL}/RobotRemote

Test Setup  Open test browser
Test Teardown  Close all browsers


*** Test Cases ***************************************************************

Scenario: As a site administrator I can add a Marcacao
  Given a logged-in site administrator
    and an add Marcacao form
   When I type 'My Marcacao' into the title field
    and I submit the form
   Then a Marcacao with the title 'My Marcacao' has been created

Scenario: As a site administrator I can view a Marcacao
  Given a logged-in site administrator
    and a Marcacao 'My Marcacao'
   When I go to the Marcacao view
   Then I can see the Marcacao title 'My Marcacao'


*** Keywords *****************************************************************

# --- Given ------------------------------------------------------------------

a logged-in site administrator
  Enable autologin as  Site Administrator

an add Marcacao form
  Go To  ${PLONE_URL}/++add++Marcacao

a Marcacao 'My Marcacao'
  Create content  type=Marcacao  id=my-marcacao  title=My Marcacao

# --- WHEN -------------------------------------------------------------------

I type '${title}' into the title field
  Input Text  name=form.widgets.IBasic.title  ${title}

I submit the form
  Click Button  Save

I go to the Marcacao view
  Go To  ${PLONE_URL}/my-marcacao
  Wait until page contains  Site Map


# --- THEN -------------------------------------------------------------------

a Marcacao with the title '${title}' has been created
  Wait until page contains  Site Map
  Page should contain  ${title}
  Page should contain  Item created

I can see the Marcacao title '${title}'
  Wait until page contains  Site Map
  Page should contain  ${title}
