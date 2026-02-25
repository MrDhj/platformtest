# -*- coding: utf-8 -*-
"""
填充测试数据：230+ 条问题、40+ 改进项，覆盖各分类/根因/状态/发现方式及无处理人无团队等场景。
运行：在项目根目录执行  py -m app.seed_data
"""
import random
from datetime import datetime, timedelta
from sqlalchemy import delete
from app.database import SessionLocal
from app.models import (
    Team,
    Person,
    Problem,
    ProductImprovement,
    problem_improvement,
)

# 团队名称
TEAMS = ["华东团队", "华南团队", "华北团队", "西北团队", "研发支撑组"]

# 每个团队的人员（姓名）
PERSONS_BY_TEAM = {
    "华东团队": ["张三", "李四", "王五", "赵六"],
    "华南团队": ["钱七", "孙八", "周九", "吴十"],
    "华北团队": ["郑一", "王二", "陈三", "刘四"],
    "西北团队": ["杨五", "黄六", "林七"],
    "研发支撑组": ["何八", "徐九", "马十", "朱一"],
}

# 问题标题模板（按类型，覆盖连接/性能/容量/备份/高可用/配置/兼容性/其他）
PROBLEM_TITLES = [
    "实例无法连接",
    "主备复制延迟超过阈值",
    "磁盘空间不足告警",
    "内存使用率持续偏高",
    "慢查询导致业务超时",
    "备份任务执行失败",
    "节点状态异常",
    "连接池耗尽",
    "WAL 堆积",
    "统计信息未更新导致执行计划劣化",
    "升级后兼容性问题",
    "参数配置不当导致 OOM",
    "网络抖动导致连接中断",
    "锁等待超时",
    "表膨胀需 vacuum",
    "索引缺失导致全表扫描",
    "权限配置错误导致访问被拒",
    "时区设置不一致",
    "字符集不匹配",
    "归档目录满",
    # 以下补充更多场景（连接类）
    "客户端连接数超限",
    "SSL 连接握手失败",
    "长连接超时断开",
    "主备连接中断",
    "只读节点同步延迟",
    "连接认证失败",
    "连接池等待队列过长",
    "代理层连接转发异常",
    # 性能类
    "CPU 使用率持续高位",
    "IO 等待时间过长",
    "批量插入性能下降",
    "复杂查询执行超时",
    "并发写入锁竞争",
    "缓存命中率低",
    "执行计划选择劣化",
    "统计信息过期导致全表扫描",
    "临时表空间不足",
    "排序溢出到磁盘",
    # 容量类
    "数据目录空间告警",
    "表空间即将用尽",
    "日志目录占用过高",
    "单表数据量过大",
    "分区表分区数过多",
    "归档未清理占用空间",
    # 备份恢复
    "全量备份超时",
    "增量备份失败",
    "恢复演练失败",
    "备份校验未通过",
    "PITR 时间点不可用",
    "备份介质不可用",
    # 高可用
    "主备切换失败",
    "脑裂检测告警",
    "仲裁节点失联",
    "副本 lag 超阈值",
    "故障转移后数据校验异常",
    "流复制断连",
    # 配置类
    "shared_buffers 设置不合理",
    "work_mem 不足导致溢出",
    "max_connections 过小",
    "日志级别配置不当",
    "自动 vacuum 未生效",
    "时区参数与业务不一致",
    "字符集与客户端不匹配",
    # 兼容性/其他
    "驱动版本与库不兼容",
    "SQL 语法差异导致迁移失败",
    "数据类型隐式转换异常",
    "死锁导致会话挂起",
    "长事务阻塞 DDL",
    "复制槽未推进",
    "逻辑复制订阅延迟",
    "扩展版本与库不兼容",
    "内核 bug 触发异常重启",
    "磁盘坏道导致读写错误",
    "内存泄漏进程 OOM",
]

# 发现方式
DISCOVERED_BY = ["监控告警", "用户反馈", "日常巡检", "压测发现", "变更后验证"]

# 问题分类
CATEGORIES = ["连接类", "性能类", "容量类", "备份恢复", "高可用", "配置类", "兼容性", "其他"]

# 根因
ROOT_CAUSES = ["运维误操作", "产品缺陷", "环境", "配置", "其他"]

# 状态
STATUSES = ["open", "in_progress", "resolved", "closed"]

# 产品改进项（缺陷/需求）- 保证五种状态各有至少 3 条，看板每列都有数据；补充更多覆盖场景
IMPROVEMENT_TITLES = [
    ("优化主备复制延迟监控", "DTS-1001", "released"),
    ("连接池参数自动调优", "DTS-1002", "in_progress"),
    ("慢查询自动 kill 策略", "DTS-1003", "planned"),
    ("备份失败重试与告警", "DTS-1004", "released"),
    ("WAL 堆积可视化与告警", "DTS-1005", "pending"),
    ("统计信息自动收集策略", "DTS-1006", "in_progress"),
    ("磁盘空间预测与告警", "DTS-1007", "closed"),
    ("内存使用率分段告警", "DTS-1008", "released"),
    ("锁等待超时可配置", "DTS-1009", "pending"),
    ("表膨胀检测与建议", "DTS-1010", "planned"),
    ("升级前兼容性检查工具", "DTS-1011", "in_progress"),
    ("参数校验与推荐值", "DTS-1012", "released"),
    ("连接中断自动重连", "DTS-1013", "closed"),
    ("索引建议报告", "DTS-1014", "pending"),
    ("权限最小化检查", "DTS-1015", "planned"),
    ("待分析-连接超时根因", "DTS-1016", "pending"),
    ("待分析-慢 SQL 归因", "DTS-1017", "pending"),
    ("已纳入-下版本容量规划", "DTS-1018", "planned"),
    ("已纳入-监控大盘优化", "DTS-1019", "planned"),
    ("已纳入-告警收敛规则", "DTS-1020", "planned"),
    ("开发中-自动故障转移", "DTS-1021", "in_progress"),
    ("开发中-备份校验任务", "DTS-1022", "in_progress"),
    ("已发布-连接池监控", "DTS-1023", "released"),
    ("已发布-慢查询报表", "DTS-1024", "released"),
    ("已闭环-历史兼容脚本", "DTS-1025", "closed"),
    ("已闭环-文档模板", "DTS-1026", "closed"),
    # 补充更多改进项，覆盖各状态与业务场景
    ("连接数限流与排队", "DTS-1027", "pending"),
    ("主备切换预检查项", "DTS-1028", "planned"),
    ("死锁检测与自动解锁", "DTS-1029", "in_progress"),
    ("长事务监控与告警", "DTS-1030", "released"),
    ("备份压缩率优化", "DTS-1031", "closed"),
    ("CPU 热点函数分析", "DTS-1032", "pending"),
    ("IO 慢盘识别", "DTS-1033", "planned"),
    ("复制槽堆积告警", "DTS-1034", "in_progress"),
    ("逻辑复制延迟看板", "DTS-1035", "released"),
    ("扩展兼容性矩阵文档", "DTS-1036", "closed"),
    ("驱动版本推荐清单", "DTS-1037", "released"),
    ("SQL 改写建议工具", "DTS-1038", "pending"),
    ("分区表自动维护", "DTS-1039", "planned"),
    ("归档清理策略可配置", "DTS-1040", "in_progress"),
    ("临时表空间自动扩展", "DTS-1041", "released"),
    ("会话级参数审计", "DTS-1042", "closed"),
    ("批量导入进度条", "DTS-1043", "pending"),
    ("PITR 时间点推荐", "DTS-1044", "planned"),
    ("磁盘坏道自检", "DTS-1045", "in_progress"),
    ("内存使用趋势预测", "DTS-1046", "released"),
]


def clear_seed_data(db):
    """按依赖顺序清空表，便于重复执行脚本。"""
    db.execute(delete(problem_improvement))
    db.execute(delete(Problem))
    db.execute(delete(ProductImprovement))
    db.execute(delete(Person))
    db.execute(delete(Team))
    db.commit()


def seed_teams_and_persons(db):
    teams = []
    persons = []
    for name in TEAMS:
        t = Team(name=name)
        db.add(t)
        db.flush()
        teams.append(t)
        for pname in PERSONS_BY_TEAM.get(name, []):
            p = Person(name=pname, team_id=t.id)
            db.add(p)
            db.flush()
            persons.append(p)
    db.commit()
    return teams, persons


def seed_improvements(db):
    improvements = []
    for title, defect_id, status in IMPROVEMENT_TITLES:
        imp = ProductImprovement(
            title=title,
            defect_id=defect_id,
            status=status,
            owner=random.choice(["研发A", "研发B", "架构组"]),
        )
        db.add(imp)
        db.flush()
        improvements.append(imp)
    db.commit()
    return improvements


def seed_problems(db, persons, teams, improvements, count=230):
    base_time = datetime.utcnow() - timedelta(days=120)
    problems = []
    for i in range(count):
        # 约 6% 无处理人、6% 无团队，覆盖“未指定”等边界场景
        no_handler = persons and random.random() < 0.06
        no_team = teams and random.random() < 0.06
        p = Problem(
            title=random.choice(PROBLEM_TITLES) + f"（案例{i+1}）",
            description=f"问题描述：第 {i+1} 条测试数据，用于界面展示与统计。覆盖分类/根因/状态/发现方式等场景。",
            occurred_at=base_time + timedelta(days=random.randint(0, 120), hours=random.randint(0, 23)),
            discovered_by=random.choice(DISCOVERED_BY),
            category=random.choice(CATEGORIES),
            root_cause=random.choice(ROOT_CAUSES),
            status=random.choice(STATUSES),
            handler_id=None if no_handler else (random.choice(persons).id if persons else None),
            team_id=None if no_team else (random.choice(teams).id if teams else None),
            resolution_hours=round(random.uniform(0.5, 12.0), 1) if random.random() > 0.25 else None,
        )
        db.add(p)
        db.flush()
        problems.append(p)
    db.commit()
    # 为部分问题关联产品改进项（约 55% 关联 1～3 个改进项，保证看板“N 个问题”有数）
    for _ in range(min(count * 3, len(problems) * 4)):
        prob = random.choice(problems)
        imp = random.choice(improvements)
        if imp not in prob.improvements:
            prob.improvements.append(imp)
    db.commit()
    return problems


def run_seed(db):
    """供 Web 或脚本调用：清空并填充测试数据，返回各表数量。"""
    clear_seed_data(db)
    teams, persons = seed_teams_and_persons(db)
    improvements = seed_improvements(db)
    problems = seed_problems(db, persons, teams, improvements, count=230)
    return {
        "problems": len(problems),
        "teams": len(teams),
        "persons": len(persons),
        "improvements": len(improvements),
    }


def main():
    db = SessionLocal()
    try:
        print("清空旧测试数据...")
        result = run_seed(db)
        print("完成。问题 %d 条，团队 %d 个，人员 %d 人，改进项 %d 个。" % (
            result["problems"], result["teams"], result["persons"], result["improvements"]))
    finally:
        db.close()


if __name__ == "__main__":
    main()
