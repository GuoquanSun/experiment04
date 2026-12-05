"""一个呼叫一次性申请所需资源，失败不得留下部分占用。"""

class ResourcePool:

    def __init__(self):
        self.owners = {}

    def acquire(self, call_id, keys):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')

    def release(self, call_id):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')
