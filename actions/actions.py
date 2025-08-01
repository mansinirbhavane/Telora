
from rasa_sdk import Action, Tracker, FormValidationAction
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.types import DomainDict
from rasa_sdk.events import SlotSet

class ValidateFormInfo(FormValidationAction):
    def name(self) -> str:
        return "validate_form_info"

    async def validate_NAME(self, slot_value: any, dispatcher: CollectingDispatcher, tracker: Tracker, domain: DomainDict) -> dict:
        if slot_value and isinstance(slot_value, str) and len(slot_value) > 0:
            return {"NAME": slot_value}
        dispatcher.utter_message(text="Please provide a valid name.")
        return {"NAME": None}

    async def validate_BRAND(self, slot_value: any, dispatcher: CollectingDispatcher, tracker: Tracker, domain: DomainDict) -> dict:
        valid_brands = ["samsung", "one plus", "oneplus", "i-phone", "nokia", "realme", "vivo"]  # Add more as needed
        if slot_value and isinstance(slot_value, str) and slot_value.lower() in valid_brands:
            return {"BRAND": slot_value.lower()}
        dispatcher.utter_message(text="Please provide a valid handset brand (e.g., Samsung, One Plus, iPhone, Nokia, Realme, Vivo).")
        return {"BRAND": None}

    async def validate_NETWORK(self, slot_value: any, dispatcher: CollectingDispatcher, tracker: Tracker, domain: DomainDict) -> dict:
        if slot_value and isinstance(slot_value, str) and len(slot_value) > 0:
            return {"NETWORK": slot_value}
        dispatcher.utter_message(text="Please specify your network (e.g., 4G, 5G).")
        return {"NETWORK": None}

class ActionYourNum(Action):
    def name(self) -> str:
        return "action_your_num"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: DomainDict) -> list:
        name = tracker.get_slot("NAME")
        if name:
            dispatcher.utter_message(text=f"Thanks for sharing, {name}! How can I assist you further?")
        else:
            dispatcher.utter_message(text="Thanks for sharing! How can I assist you further?")
        return []
