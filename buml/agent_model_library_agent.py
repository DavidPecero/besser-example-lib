###############
# AGENT MODEL #
###############
import datetime
from besser.BUML.metamodel.state_machine.state_machine import Body, Condition, ConfigProperty, CustomCodeAction
from besser.BUML.metamodel.state_machine.agent import Agent, AgentReply, LLMReply, RAGReply, DBReply, LLMOpenAI, LLMHuggingFace, LLMHuggingFaceAPI, LLMReplicate, RAGVectorStore, RAGTextSplitter
from besser.BUML.metamodel.structural import Metadata
import operator

agent = Agent('Library_Agent')

agent.add_property(ConfigProperty('websocket_platform', 'websocket.host', '0.0.0.0'))
agent.add_property(ConfigProperty('websocket_platform', 'websocket.port', 8765))
agent.add_property(ConfigProperty('websocket_platform', 'streamlit.host', '0.0.0.0'))
agent.add_property(ConfigProperty('websocket_platform', 'streamlit.port', 5000))
agent.add_property(ConfigProperty('nlp', 'nlp.language', 'en'))
agent.add_property(ConfigProperty('nlp', 'nlp.region', 'US'))
agent.add_property(ConfigProperty('nlp', 'nlp.timezone', 'Europe/Madrid'))
agent.add_property(ConfigProperty('nlp', 'nlp.pre_processing', True))
agent.add_property(ConfigProperty('nlp', 'nlp.intent_threshold', 0.4))
agent.add_property(ConfigProperty('nlp', 'nlp.openai.api_key', 'YOUR-API-KEY'))
agent.add_property(ConfigProperty('nlp', 'nlp.hf.api_key', 'YOUR-API-KEY'))
agent.add_property(ConfigProperty('nlp', 'nlp.replicate.api_key', 'YOUR-API-KEY'))

# INTENTS
openinghours = agent.new_intent('OpeningHours', [
    'what are the opening hours?',
    'library hours',
    'when do you open?',
    'hours of operation',
],
description="Asking for the opening hours of the library.")
cheapestbook = agent.new_intent('CheapestBook', [
    'how to get the title of the cheapest book of an author?',
    'I want to know the cheapest book',
    'which is the cheapest book?',
],
)
contact = agent.new_intent('Contact', [
    'I need to speak to someone',
    'contact support',
    'human assistance',
],
description="Requesting to speak with a human assistant.")
other = agent.new_intent('Other', [
],
description="Any other question.")

# STATES
greeting = agent.new_state('Greeting', initial=True)
idle = agent.new_state('Idle')
openinghoursstate = agent.new_state('OpeningHoursState')
cheapestbookstate = agent.new_state('CheapestBookState')
contactstate = agent.new_state('ContactState')

# Greeting state
greeting_body = Body('Greeting_body')
greeting_body.add_action(AgentReply('Welcome to the library support system!'))

greeting.set_body(greeting_body)
greeting.go_to(idle)

# Idle state
idle_body = Body('Idle_body')
idle_body.add_action(AgentReply('How can I assist you today?'))

idle.set_body(idle_body)
idle.when_intent_matched(openinghours).go_to(openinghoursstate)

idle.when_intent_matched(cheapestbook).go_to(cheapestbookstate)

idle.when_intent_matched(contact).go_to(contactstate)

# OpeningHoursState state
openinghoursstate_body = Body('OpeningHoursState_body')
openinghoursstate_body.add_action(AgentReply('Our opening hours are Monday–Friday 9 AM–6 PM.'))
openinghoursstate_body.add_action(AgentReply('Saturday 10 AM–4 PM. Closed Sunday.'))

openinghoursstate.set_body(openinghoursstate_body)
openinghoursstate.go_to(idle)

# CheapestBookState state
cheapestbookstate_body = Body('CheapestBookState_body')
cheapestbookstate_body.add_action(AgentReply('To get the cheapest book of an author, follow these steps:'))
cheapestbookstate_body.add_action(AgentReply('1. Go to the Library tab.'))
cheapestbookstate_body.add_action(AgentReply('2. In the table, select the library where you want to search.'))
cheapestbookstate_body.add_action(AgentReply('3. Click on “Cheapest Book”.'))
cheapestbookstate_body.add_action(AgentReply('4. Select an author and click “Execute”.'))

cheapestbookstate.set_body(cheapestbookstate_body)
cheapestbookstate.go_to(idle)

# ContactState state
contactstate_body = Body('ContactState_body')
contactstate_body.add_action(AgentReply('You can contact a librarian at library@example.com or call +1 555-123-4567.'))
contactstate_body.add_action(AgentReply('They will get back to you shortly.'))

contactstate.set_body(contactstate_body)
contactstate.go_to(idle)

