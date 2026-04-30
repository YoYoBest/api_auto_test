# 基金管理（子基金详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /tzzjjDetail 路由，实际页面为 src/views/fundPlat/tzzjjDetail/index.vue。
- 一级模块固定归到基金管理；二级模块使用页面 Title/value-title 或 modalTitle 定位出的业务标题。
- 接口匹配仍以前端 @/api URL 能否在后端 controller 中找到为准，匹配不到后端的接口不输出。

## 入口文件
- `src/router/index.js`
- `src/views/fundPlat/tzzjjDetail/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/View.vue`, `src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`
- `POST /BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`

### 基金立项
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/lixiang/index.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`
- `GET /projAppInfo/detail/{param}` | 接口名：`获取项目立项信息详情` | 函数：`projAppInfoDetail` | API文件：`src/api/zijijin/index.js:106` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`、`src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`
- `POST /projAppInfo/add` | 接口名：`新增项目立项信息` | 函数：`projAppInfoSave` | API文件：`src/api/zijijin/index.js:97` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`
- `GET /commTvoteMag/detailsList` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`

### 基金尽调
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`, `src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/jindiao/View.vue`
- `POST /duediligencerpt/list` | 接口名：`尽职调查报告列表` | 函数：`duediligencerptList` | API文件：`src/api/zijijin/index.js:114` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`
- `DELETE /duediligencerpt/delete/{param}` | 接口名：`删除尽职调查报告` | 函数：`duediligencerptDelete` | API文件：`src/api/zijijin/index.js:372` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`
- `POST /duediligencerpt/add` | 接口名：`新增尽职调查报告` | 函数：`duediligencerptSave` | API文件：`src/api/zijijin/index.js:355` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`
- `GET /duediligencerpt/detail/{param}` | 接口名：`获取尽职调查报告详情` | 函数：`duediligencerptDetail` | API文件：`src/api/zijijin/index.js:364` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/jindiao/View.vue`

### 投资决策
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tzjc/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/print.vue`
- `GET /projAppInfo/detail/{param}` | 接口名：`获取项目立项信息详情` | 函数：`projAppInfoDetail` | API文件：`src/api/zijijin/index.js:106` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`、`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `GET /projDecision/detail/{param}` | 接口名：`获取决策表详情` | 函数：`projDecisionDetail` | API文件：`src/api/zijijin/index.js:502` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`、`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `POST /projDecision/add` | 接口名：`新增决策表` | 函数：`projDecisionSave` | API文件：`src/api/zijijin/index.js:493` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `GET /commTvoteMag/detailsList` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/print.vue`

### 协议列表
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/View.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/print.vue`
- `POST /contractFile/list` | 接口名：`项目合同文件信息列表` | 函数：`contractFileList` | API文件：`src/api/zijijin/index.js:518` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`
- `DELETE /contractFile/delete/{param}` | 接口名：`删除项目合同文件信息` | 函数：`contractFileDelete` | API文件：`src/api/zijijin/index.js:536` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`
- `GET /contractFile/detail/{param}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFileDetail` | API文件：`src/api/zijijin/index.js:544` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/xylb/View.vue`

### 投资资金支付
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/View.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/print.vue`
- `POST /payment/list` | 接口名：`投资支付表（四合一）列表` | 函数：`paymentList` | API文件：`src/api/zijijin/index.js:552` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`、`src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`
- `DELETE /payment/delete/{param}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentDelete` | API文件：`src/api/zijijin/index.js:570` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`
- `GET /payment/detail/{param}` | 接口名：`获取投资支付表（四合一）详情` | 函数：`paymentDetail` | API文件：`src/api/zijijin/index.js:578` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/tzzjzf/View.vue`

### 重大事项
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/View.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/print.vue`
- `POST /threeMeeting/list` | 接口名：`投资基金三会事项信息/重大事项列表` | 函数：`threeMeetingList` | API文件：`src/api/zijijin/index.js:593` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`
- `DELETE /threeMeeting/delete/{param}` | 接口名：`删除投资基金三会事项信息/重大事项` | 函数：`threeMeetingDelete` | API文件：`src/api/zijijin/index.js:611` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`
- `POST /threeMeeting/add` | 接口名：`新增投资基金三会事项信息/重大事项` | 函数：`threeMeetingSave` | API文件：`src/api/zijijin/index.js:602` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`
- `GET /threeMeeting/detail/{param}` | 接口名：`获取投资基金三会事项信息/重大事项详情` | 函数：`threeMeetingDetail` | API文件：`src/api/zijijin/index.js:619` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/zdsx/View.vue`

### 定期报告
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`, `src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/dqbg/View.vue`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValueRptList` | API文件：`src/api/mujijin/index.js:270` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`
- `POST /epValueRpt/delete/{param}` | 接口名：`删除定期分析报告` | 函数：`epValueRptDelete` | API文件：`src/api/mujijin/index.js:288` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`epValueRptSave` | API文件：`src/api/mujijin/index.js:279` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`
- `GET /epValueRpt/detail/{param}` | 接口名：`定期分析报告详细信息` | 函数：`epValueRptDetail` | API文件：`src/api/mujijin/index.js:296` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/dqbg/View.vue`

### 退出记录
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tcjl/View.vue`
- `POST /quitApply/list` | 接口名：`项目退出申请列表` | 函数：`quitApplyList` | API文件：`src/api/zijijin/index.js:627` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`
- `DELETE /quitApply/delete/{param}` | 接口名：`删除项目退出申请` | 函数：`quitApplyDelete` | API文件：`src/api/zijijin/index.js:645` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`
- `POST /quitApply/add` | 接口名：`新增项目退出申请` | 函数：`quitApplySave` | API文件：`src/api/zijijin/index.js:636` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`
- `GET /quitApply/detail/{param}` | 接口名：`获取项目退出申请详情` | 函数：`quitApplyDetail` | API文件：`src/api/zijijin/index.js:653` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/tcjl/View.vue`

### 文件库
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/baseChangeRecord.vue`
- `POST /handleRecord/list` | 接口名：`变更记录列表` | 函数：`recordList` | API文件：`src/api/mujijin/index.js:309` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/baseChangeRecord.vue`
