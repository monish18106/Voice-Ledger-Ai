from typing import Any


class WhatsAppFormatter:

    @staticmethod
    def format_pipeline_result(
        pipeline_result: dict[str, Any],
    ) -> str:

        if not pipeline_result.get("success"):

            return (
                "❌ VoiceLedger AI\n\n"
                "Unable to process your request."
            )

        intent = pipeline_result.get("intent")

        result = pipeline_result.get("result", {})

        if intent == "create_order":

            return (
                "✅ Order Created Successfully\n\n"
                f"Order ID : {result.get('order_id', '-')}\n"
                f"Customer : {result.get('customer', '-')}\n"
                f"Status : {result.get('status', '-')}"
            )

        elif intent == "create_customer":

            return (
                "✅ Customer Added\n\n"
                f"Customer ID : {result.get('customer_id', '-')}\n"
                f"Name : {result.get('name', '-')}\n"
                f"Phone : {result.get('phone', '-')}"
            )

        elif intent == "owner_query":

            return (
                "📊 VoiceLedger AI\n\n"
                f"{result}"
            )

        return (
            "✅ VoiceLedger AI\n\n"
            "Your request has been processed successfully."
        )