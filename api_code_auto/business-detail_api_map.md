# 投后管理（投后管理详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /businessDetail 路由，实际页面为 src/views/businessView/index.vue。
- 一级模块归到投后管理；二级模块使用页面 Title/value-title。
- 仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入。

## 入口文件
- `src/router/index.js`
- `src/views/businessView/index.vue`

## 模块接口

### 企业基本信息
- 组件文件：`src/views/businessView/detail/base-detail.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/businessView/detail/base-detail.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`getIndustryInfo` | API文件：`src/api/ei-web/resourcePool.js:58` | 来源组件：`src/views/businessView/detail/base-detail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/{param}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`

### 财务信息
- 组件文件：`src/views/businessView/financeInfo/index.vue`, `src/views/businessView/financeInfo/components/formPage.vue`
- `GET /enteMFina/deleteEnteMFinaInfo` | 接口名：`财务删除` | 函数：`deleteEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:683` | 来源组件：`src/views/businessView/financeInfo/index.vue`
- `POST /enteMFina/enteMFinaInfoList` | 接口名：`财务列表` | 函数：`enteMFinaInfoListNew` | API文件：`src/api/ei-web/businessView.js:698` | 来源组件：`src/views/businessView/financeInfo/index.vue`
- `POST /enteMFina/addEnteMFinaInfo` | 接口名：`财务新增` | 函数：`addEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:660` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`
- `POST /enteMFina/updateEnteMFinaInfo` | 接口名：`财务更新` | 函数：`updateEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:668` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`
- `GET /enteMFina/fundEnteMFinaInfo/detail/{param}` | 接口名：`财务详情` | 函数：`fundEnteMFinaInfoDetailNew` | API文件：`src/api/ei-web/businessView.js:676` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`

### 项目走访
- 组件文件：`src/views/businessView/projVisit/index.vue`, `src/views/businessView/projVisit/components/update.vue`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/views/businessView/projVisit/index.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/businessView/projVisit/index.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/businessView/projVisit/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/businessView/projVisit/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/businessView/projVisit/components/update.vue`

### 项目进展
- 组件文件：`src/views/businessView/projProcess/index.vue`, `src/views/businessView/activitiesProgress/index.vue`, `src/views/businessView/projProcess/personS.vue`, `src/views/businessView/activitiesProgress/components/quillEditora.vue`, `src/views/businessView/activitiesProgress/components/listView.vue`, `src/views/businessView/activitiesProgress/components/editText.vue`, `src/views/businessView/milestone/index.vue`, `src/views/businessView/milestone/components/update.vue`, `src/api/ei-web/businessView.js`, `src/api/ei-web/common.js`
- `GET /projectdebriefing/list` | 接口名：`任务执行情况列表` | 函数：`projProcessList` | API文件：`src/api/ei-web/projPart.js:1835` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `POST /projectdebriefing/add` | 接口名：`新增` | 函数：`projProcessAdd` | API文件：`src/api/ei-web/projPart.js:1844` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `DELETE /projectdebriefing/delete/{param}` | 接口名：`删除` | 函数：`projProcessDel` | API文件：`src/api/ei-web/projPart.js:1860` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `POST /projectProgress/list` | 接口名：`项目进展列表` | 函数：`projectProgressList` | API文件：`src/api/ei-web/businessView.js:44` | 来源组件：`src/views/businessView/activitiesProgress/components/listView.vue`、`src/api/ei-web/businessView.js`
- `POST /mileStone/list` | 接口名：`项目里程碑事件表列表` | 函数：`milestoneList` | API文件：`src/api/ei-web/personnelAssignment.js:43` | 来源组件：`src/views/businessView/milestone/index.vue`
- `DELETE /mileStone/delete/{param}` | 接口名：`删除项目里程碑事件表` | 函数：`milestoneDelete` | API文件：`src/api/ei-web/personnelAssignment.js:66` | 来源组件：`src/views/businessView/milestone/index.vue`
- `GET /afterFunder/contributor` | 接口名：`投后出资主体列表` | 函数：`afterFunderContributor` | API文件：`src/api/project/index.js:89` | 来源组件：`src/views/businessView/milestone/index.vue`、`src/views/businessView/milestone/components/update.vue`
- `POST /mileStone/add` | 接口名：`新增项目里程碑事件表` | 函数：`milestoneAdd` | API文件：`src/api/ei-web/personnelAssignment.js:51` | 来源组件：`src/views/businessView/milestone/components/update.vue`
- `GET /mileStone/detail/{param}` | 接口名：`获取项目里程碑事件表详情` | 函数：`milestoneDetail` | API文件：`src/api/ei-web/personnelAssignment.js:59` | 来源组件：`src/views/businessView/milestone/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 后续融资管理
- 组件文件：`src/views/businessView/Subsequentfinancing/index.vue`, `src/views/businessView/Subsequentfinancing/components/update.vue`, `src/views/businessView/Subsequentfinancing/components/updatedetail.vue`, `src/api/ei-web/common.js`
- `POST /followupFinancing/followupFinancingList` | 接口名：`获取后续融资列表` | 函数：`followupFinancingfollowupFinancingList` | API文件：`src/api/zijijin/index.js:284` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /followupFinancing/delete` | 接口名：`删除信息` | 函数：`followupFinancingdelete` | API文件：`src/api/zijijin/index.js:444` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /afterFunder/contributor` | 接口名：`投后出资主体列表` | 函数：`afterFunderContributor` | API文件：`src/api/project/index.js:89` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /followupFinancing/detail/{param}` | 接口名：`详细信息` | 函数：`followupFinancingdetail` | API文件：`src/api/ei-web/projPart.js:1302` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`、`src/views/businessView/Subsequentfinancing/components/updatedetail.vue`
- `POST /followupFinancing/save` | 接口名：`保存后续融资` | 函数：`followupFinancingsave` | API文件：`src/api/ei-web/projPart.js:1352` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`、`src/views/businessView/Subsequentfinancing/components/updatedetail.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 委派人员管理
- 组件文件：`src/views/businessView/personnelAssignment/index.vue`, `src/views/businessView/personnelAssignment/components/update.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `DELETE /dispatch/delete/{param}` | 接口名：`删除人员委派数据表` | 函数：`dispatchDelete` | API文件：`src/api/ei-web/personnelAssignment.js:21` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `GET /dispatch/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchList` | API文件：`src/api/ei-web/personnelAssignment.js:28` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `GET /dispatch/detail/{param}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchDetail` | API文件：`src/api/ei-web/personnelAssignment.js:36` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`、`src/views/businessView/personnelAssignment/components/update.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `POST /dispatch/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchAdd` | API文件：`src/api/ei-web/personnelAssignment.js:4` | 来源组件：`src/views/businessView/personnelAssignment/components/update.vue`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/views/businessView/personnelAssignment/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /afterVote/detailMc/{param}` | 接口名：`获取详情` | 函数：`afterVotedetailMc` | API文件：`src/api/ei-web/projPart.js:231` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /afterVote/addMc` | 接口名：`新增` | 函数：`afterVoteaddMc` | API文件：`src/api/ei-web/projPart.js:1426` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /afterVote/listMc` | 接口名：`下属公司流程列表` | 函数：`afterVotelistMc` | API文件：`src/api/zijijin/index.js:347` | 来源组件：`src/api/zijijin/index.js`

### 投后表决事项
- 组件文件：`src/views/businessView/projAfterVote/index.vue`, `src/views/businessView/afterVote/index.vue`, `src/views/businessView/projAfterVote/voteForm.vue`, `src/views/businessView/afterVote/voteFormdetail.vue`, `src/views/businessView/afterVote/voteForm.vue`, `src/views/businessView/afterVote/unVoteForm.vue`, `src/views/businessView/afterVote/freedback.vue`, `src/api/ei-web/afterVote.js`
- `POST /afterVote/afterList` | 接口名：`列表` | 函数：`afterList` | API文件：`src/api/ei-web/afterVote.js:10` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/addProjAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addProjAfterVote` | API文件：`src/api/ei-web/afterVote.js:41` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /afterVote/afterVoteDetail/{param}` | 接口名：`投后表决事项` | 函数：`afterVoteDetail` | API文件：`src/api/ei-web/afterVote.js:61` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/views/businessView/projAfterVote/voteForm.vue`、`src/api/ei-web/afterVote.js`
- `DELETE /afterVote/fundDelete/{param}` | 接口名：`删除` | 函数：`fundDelete` | API文件：`src/api/ei-web/afterVote.js:73` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/list` | 接口名：`列表` | 函数：`list` | API文件：`src/api/ei-web/afterVote.js:3` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/add` | 接口名：`新增` | 函数：`add` | API文件：`src/api/ei-web/afterVote.js:18` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /afterVote/detail/{param}` | 接口名：`获取详情` | 函数：`detail` | API文件：`src/api/ei-web/afterVote.js:48` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`、`src/api/ei-web/afterVote.js`
- `DELETE /afterVote/delete/{param}` | 接口名：`删除` | 函数：`del` | API文件：`src/api/ei-web/afterVote.js:67` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /dispatch/detailByEnts` | 接口名：`获取投资协议数据表_我方投资金额累加_自有投资金额累加` | 函数：`detailByEnts` | API文件：`src/api/ei-web/afterVote.js:88` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/views/businessView/afterVote/index.vue`
- `GET /fundSeal/page` | 接口名：`用印申请表列表` | 函数：`fundSealPage` | API文件：`src/api/ei-web/afterVote.js:104` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /proj/init` | 接口名：`基金投后表决事项` | 函数：`projInitAfter` | API文件：`src/api/ei-web/afterVote.js:119` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`、`src/api/ei-web/afterVote.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`
- `GET /proj/listForInvestor` | 接口名：`项目企业维度顶部项目信息列表` | 函数：`projlistForInvestor` | API文件：`src/api/project/index.js:18` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /proj/initAfter` | 接口名：`投后信息初始化` | 函数：`projInfoAfter` | API文件：`src/api/project/index.js:76` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderlist` | API文件：`src/api/project/index.js:82` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/businessView/afterVote/freedback.vue`
- `POST /afterVote/addAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addAfterVote` | API文件：`src/api/ei-web/afterVote.js:25` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/updateVote` | 接口名：`投后表决流程中修改数据` | 函数：`updateVote` | API文件：`src/api/ei-web/afterVote.js:33` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /afterVote/fundDetail/{param}` | 接口名：`基金-投后投委会详情` | 函数：`afterDetail` | API文件：`src/api/ei-web/afterVote.js:54` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /fund/initAfter` | 接口名：`基金投后表决事项` | 函数：`fundInitAfter` | API文件：`src/api/ei-web/afterVote.js:111` | 来源组件：`src/api/ei-web/afterVote.js`

### 我方定期估值
- 组件文件：`src/views/businessView/valuation/valuationPage.vue`, `src/views/businessView/valuation/components/formPage.vue`, `src/api/ei-web/fundDetail.js`
- `GET /projValuation/objectValuationList` | 接口名：`投后列表` | 函数：`objectValuationPage` | API文件：`src/api/ei-web/externalProj.js:132` | 来源组件：`src/views/businessView/valuation/valuationPage.vue`
- `DELETE /projValuation/delete/{param}` | 接口名：`定期估值删除` | 函数：`projValuationDel` | API文件：`src/api/ei-web/externalProj.js:140` | 来源组件：`src/views/businessView/valuation/valuationPage.vue`
- `GET /projValuation/projReceiptQuit/getAfterInitInfo` | 接口名：`内部项目回收款详情` | 函数：`getAfterInitInfo` | API文件：`src/api/ei-web/externalProj.js:154` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /projValuation/add` | 接口名：`新增项目估值接口` | 函数：`projValuationAdd` | API文件：`src/api/ei-web/externalProj.js:161` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /projValuation/update/{param}` | 接口名：`修改` | 函数：`projValuationUpdate` | API文件：`src/api/ei-web/externalProj.js:168` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `GET /projValuation/detainfo/{param}` | 接口名：`详情` | 函数：`projValuationDetail` | API文件：`src/api/ei-web/externalProj.js:175` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /followupFinancing/followupFinancingList` | 接口名：`获取后续融资列表` | 函数：`followupFinancingfollowupFinancingList` | API文件：`src/api/zijijin/index.js:284` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `GET /fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`

### 定期报告
- 组件文件：`src/views/businessView/report/reportPage.vue`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValuRptList` | API文件：`src/api/ei-web/externalProj.js:181` | 来源组件：`src/views/businessView/report/reportPage.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`saveEpValuRptInfo` | API文件：`src/api/ei-web/externalProj.js:188` | 来源组件：`src/views/businessView/report/reportPage.vue`
- `POST /epValueRpt/delete/{param}` | 接口名：`删除定期分析报告` | 函数：`deleteEpValuRpt` | API文件：`src/api/ei-web/externalProj.js:195` | 来源组件：`src/views/businessView/report/reportPage.vue`

### 项目回收款
- 组件文件：`src/views/businessView/reclaim/reclaimPage.vue`, `src/views/businessView/reclaim/components/formPage.vue`
- `POST /projReceiptQuit/projRecoveryList` | 接口名：`退出执行列表` | 函数：`projRecoveryList` | API文件：`src/api/ei-web/externalProj.js:91` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `GET /projReceiptQuit/delete/{param}` | 接口名：`根据url的id来删除退出执行详细信息` | 函数：`delProjRecovery` | API文件：`src/api/ei-web/externalProj.js:111` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `GET /projReceiptQuit/sumAmount` | 接口名：`金额合计` | 函数：`sumAmount` | API文件：`src/api/ei-web/externalProj.js:118` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`、`src/views/businessView/reclaim/components/formPage.vue`
- `GET /payment/getSumActualAmount` | 接口名：`我方本期实缴金额合计` | 函数：`getSumActualAmount` | API文件：`src/api/ei-web/externalProj.js:84` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`
- `POST /projReceiptQuit/addProjRecovery` | 接口名：`外部新增项目回收款` | 函数：`addProjRecovery` | API文件：`src/api/ei-web/externalProj.js:98` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`
- `GET /projReceiptQuit/getProjRecoveryDetail/{param}` | 接口名：`外部项目回收款详情` | 函数：`getProjRecoveryDetail` | API文件：`src/api/ei-web/externalProj.js:105` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`

### 人才引进情况
- 组件文件：`src/views/businessView/attract/index.vue`, `src/api/ei-web/common.js`
- `POST /person/list` | 接口名：`人才引进数据表列表` | 函数：`personList` | API文件：`src/api/ei-web/reinvestment.js:75` | 来源组件：`src/views/businessView/attract/index.vue`
- `POST /person/add` | 接口名：`新增人才引进数据表` | 函数：`personAdd` | API文件：`src/api/ei-web/reinvestment.js:82` | 来源组件：`src/views/businessView/attract/index.vue`
- `DELETE /person/delete/{param}` | 接口名：`删除人才引进数据表` | 函数：`personDel` | API文件：`src/api/ei-web/reinvestment.js:89` | 来源组件：`src/views/businessView/attract/index.vue`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/attract/index.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 盈利预测
- 组件文件：`src/views/businessView/postInvestmentResearch/index.vue`, `src/views/businessView/postInvestmentResearch/components/beforeInve.vue`, `src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterResearch/list` | 接口名：`盈利预测列表` | 函数：`projAfterResearchList` | API文件：`src/api/ei-web/projPart.js:927` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `DELETE /projAfterResearch/delete` | 接口名：`删除盈利预测列表盈利预测` | 函数：`deleteProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:953` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `GET /projAfterResearch/check/{param}` | 接口名：`根据企业id判断是否存在预测信息` | 函数：`projAfterResearchCheck` | API文件：`src/api/ei-web/projPart.js:968` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `POST /projAfterResearch/add` | 接口名：`新增盈利预测列表盈利预测` | 函数：`addProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:936` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `POST /projAfterResearch/update` | 接口名：`修改盈利预测列表盈利预测` | 函数：`updateProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:945` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterResearch/detail/{param}` | 接口名：`获取盈利预测列表盈利预测详情` | 函数：`detailProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:960` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterBusinessIndicators/list` | 接口名：`投后调研-经营指标信息列表` | 函数：`projAfterBusinessIndicators` | API文件：`src/api/ei-web/projPart.js:991` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`
- `GET /projAfterResearch/forecast/{param}` | 接口名：`获取项目预测信息` | 函数：`projAfterResearchForecast` | API文件：`src/api/ei-web/projPart.js:976` | 来源组件：`src/views/businessView/postInvestmentResearch/components/update.vue`

### 投后管理报告
- 组件文件：`src/views/businessView/afterInvestment/index.vue`, `src/views/businessView/afterInvestment/voteForm.vue`, `src/api/ei-web/afterReport.js`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/sendNotice` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `DELETE /afterReport/delete/{param}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/detail/{param}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateCompany` | 接口名：`根据企业id  生成企业投后报告数据` | 函数：`afterReportGenerateCompany` | API文件：`src/api/ei-web/afterReport.js:81` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`、`src/api/ei-web/afterReport.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`
- `GET /afterReport/generateFund/{param}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/api/ei-web/afterReport.js`

### 协议执行情况
- 组件文件：`src/views/businessView/projInveSituation/index.vue`, `src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractOther/afterlist` | 接口名：`投资协议执行情况 -列表` | 函数：`contractOtherAfterlist` | API文件：`src/api/ei-web/inveSituation.js:13` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `DELETE /contractOther/delete/{param}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `GET /contractOther/detail/{param}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractFile/afterDetail/{param}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFileAfterDetail` | API文件：`src/api/ei-web/projPart.js:865` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`

### 文件库
- 未在对应组件文件中识别到直接 import 的 `src/api` 接口。
