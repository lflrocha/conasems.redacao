# ============================================================================
# DEXTERITY ROBOT TESTS
# ============================================================================
#
# Run this robot test stand-alone:
#
#  $ bin/test -s conasems.redacao -t test_pauta.robot --all
#
# Run this robot test with robot server (which is faster):
#
# 1) Start robot server:
#
# $ bin/robot-server --reload-path src conasems.redacao.testing.CONASEMS_REDACAO_ACCEPTANCE_TESTING
#
# 2) Run robot tests:
#
# $ bin/robot /src/conasems/redacao/tests/robot/test_pauta.robot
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

Scenario: As a site administrator I can add a Pauta
  Given a logged-in site administrator
    and an add Pauta form
   When I type 'My Pauta' into the title field
    and I submit the form
   Then a Pauta with the title 'My Pauta' has been created

Scenario: As a site administrator I can view a Pauta
  Given a logged-in site administrator
    and a Pauta 'My Pauta'
   When I go to the Pauta view
   Then I can see the Pauta title 'My Pauta'


*** Keywords *****************************************************************

# --- Given ------------------------------------------------------------------

a logged-in site administrator
  Enable autologin as  Site Administrator

an add Pauta form
  Go To  ${PLONE_URL}/++add++Pauta

a Pauta 'My Pauta'
  Create content  type=Pauta  id=my-pauta  title=My Pauta

# --- WHEN -------------------------------------------------------------------

I type '${title}' into the title field
  Input Text  name=form.widgets.IBasic.title  ${title}

I submit the form
  Click Button  Save

I go to the Pauta view
  Go To  ${PLONE_URL}/my-pauta
  Wait until page contains  Site Map


# --- THEN -------------------------------------------------------------------

a Pauta with the title '${title}' has been created
  Wait until page contains  Site Map
  Page should contain  ${title}
  Page should contain  Item created

I can see the Pauta title '${title}'
  Wait until page contains  Site Map
  Page should contain  ${title}
