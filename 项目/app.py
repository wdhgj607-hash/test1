from flask import Flask, request, jsonify
from intent_classifier import classify_intent
from agents import TechSupportAgent, OrderQueryAgent, ComplaintAgent, DefaultAgent

app = Flask(__name__)

# 根据意图分配Agent
def assign_agent(intent, user_request):
    if intent == "技术支持":
        agent = TechSupportAgent()
    elif intent == "订单查询":
        agent = OrderQueryAgent()
    elif intent == "投诉处理":
        agent = ComplaintAgent()
    else:
        agent = DefaultAgent()

    return agent.handle_request(user_request)

@app.route('/support', methods=['POST'])
def support():
    user_input = request.json.get("user_input")
    if not user_input:
        return jsonify({"error": "No input provided"}), 400

    # 识别用户意图
    intent = classify_intent(user_input)
    
    # 分配Agent处理请求
    response = assign_agent(intent, user_input)
    
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
