"""学生综合任务：串联号码、资源、话路、超时和话单。"""
from src.kernel import Kernel, Call
from src.config import DIAL_MS, RING_MS
from src.routing import resolve
from src.records import make_record
from src.switch_models import Endpoint
from src.switch_connections import connect_pair, disconnect_pair

class Project(Kernel):

    def finish(self, c, reason):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')

    def answer(self, c):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')

    def dial(self, c):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')

    def handle(self, e):
        """按README中的接口约定与验收场景实现。"""
        raise NotImplementedError('请完成实验四任务')
