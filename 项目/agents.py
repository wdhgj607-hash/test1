class TechSupportAgent:
    def handle_request(self, request):
        # 模拟处理技术问题
        return "您的技术问题已经记录，我们将尽快处理。"

class OrderQueryAgent:
    def handle_request(self, request):
        # 模拟处理订单查询
        return "订单状态已更新，您可以在订单页面查看详情。"

class ComplaintAgent:
    def handle_request(self, request):
        # 模拟处理投诉
        return "您的投诉已收到，我们的客服会尽快与您联系。"

class DefaultAgent:
    def handle_request(self, request):
        # 默认处理方法
        return "抱歉，我无法理解您的问题。请稍后重试。"
