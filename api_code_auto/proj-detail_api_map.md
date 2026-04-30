# 投前管理（投前管理详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /projDetail 路由，实际页面为 src/views/projPart/projDetail/index.vue。
- 一级模块归到投前管理；二级模块使用页面 Title/value-title。
- 仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入。

## 入口文件
- `src/router/index.js`
- `src/views/projPart/projDetail/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/projPart/projInfo/index.vue`, `src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /back/addPoolApply` | 接口名：`资源池入库申请` | 函数：`addPoolApply` | API文件：`src/api/ei-web/resourcePool.js:182` | 来源组件：`src/views/projPart/projInfo/index.vue`
- `GET /fundInfo/cashRegister/{param}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/getHeadInfo/{param}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/{param}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/api/zijijin/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 项目立项
- 组件文件：`src/views/projPart/fundestablishment/index.vue`, `src/views/projPart/fundestablishment/components/update.vue`, `src/views/projPart/fundestablishment/components/updatedetail.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projAppInfo.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /meetingDetail/projAppList` | 接口名：`项目立项列表` | 函数：`meetingDetailProjAppList` | API文件：`src/api/zijijin/index.js:157` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `GET /meetingDetail/projAppDetail/{param}` | 接口名：`项目立项详情` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/zijijin/index.js:171` | 来源组件：`src/views/projPart/fundestablishment/index.vue`、`src/views/projPart/fundestablishment/components/update.vue`
- `DELETE /meetingDetail/delete/{param}` | 接口名：`议案删除` | 函数：`meetingDetailprojMeetingDelete` | API文件：`src/api/zijijin/index.js:177` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/fundestablishment/index.vue`、`src/views/projPart/fundestablishment/components/update.vue`、`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`、`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`
- `POST /meetingDetail/addProjApp` | 接口名：`新增项目立项` | 函数：`meetingDetailaddProjApp` | API文件：`src/api/zijijin/index.js:164` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `POST /meetingDetail/addFundApp` | 接口名：`新增基金立项` | 函数：`meetingDetailaddFundApp` | API文件：`src/api/ei-web/projPart.js:1188` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /projAppInfo/updateFlow` | 接口名：`立项流程中更新` | 函数：`projAppInfoUpdateFlow` | API文件：`src/api/ei-web/common.js:110` | 来源组件：`src/api/ei-web/common.js`
- `GET /projAppInfo/detail/{param}` | 接口名：`获取项目立项信息详情` | 函数：`detail` | API文件：`src/api/ei-web/projAppInfo.js:3` | 来源组件：`src/api/ei-web/projAppInfo.js`
- `POST /projAppInfo/add` | 接口名：`新增项目立项信息` | 函数：`add` | API文件：`src/api/ei-web/projAppInfo.js:10` | 来源组件：`src/api/ei-web/projAppInfo.js`
- `POST /projAppInfo/appInfo/saveAppInfo` | 接口名：`投资决策` | 函数：`saveDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:273` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /projAppInfo/appInfo/appInfoDetail` | 接口名：`投资决策详情` | 函数：`detailDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:281` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 项目尽调
- 组件文件：`src/views/projPart/investigate/index.vue`, `src/views/projPart/investigate/form.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/views/projPart/investigate/index.vue`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/views/projPart/investigate/index.vue`
- `DELETE /surveyPlan/delete/{param}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/views/projPart/investigate/index.vue`
- `GET /surveyPlan/detail/{param}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/views/projPart/investigate/form.vue`

### 所属企业预审会
- 组件文件：`src/views/projPart/projInveMeeting/index.vue`, `src/views/projPart/projInveMeeting/components/update.vue`, `src/views/projPart/projInveMeeting/components/updatedetail.vue`, `src/views/projPart/projInveMeeting/components/feedback.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`、`src/views/projPart/projInveMeeting/components/update.vue`、`src/views/projPart/projInveMeeting/components/updatedetail.vue`、`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/projMeetingDetail` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`、`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `POST /meetingDetail/addProjMeeting` | 接口名：`项目保存预审会` | 函数：`meetingDetailaddProjMeeting` | API文件：`src/api/ei-web/projPart.js:1160` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`、`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/riskDeatil` | 接口名：`获取议案价值与风险判断表详情` | 函数：`meetingDetailriskDeatil` | API文件：`src/api/ei-web/projPart.js:157` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/financeDeatil` | 接口名：`获取财务信息` | 函数：`meetingDetailfinanceDeatil` | API文件：`src/api/ei-web/projPart.js:169` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/termsDeatil` | 接口名：`获取拟定主要条款信息` | 函数：`meetingDetailtermsDeatil` | API文件：`src/api/ei-web/projPart.js:175` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /meetingDetail/addFundInvestmentMeeting` | 接口名：`基金投委会` | 函数：`addFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:65` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/pageFundInvestmentMeeting` | 接口名：`基金投委会分页` | 函数：`pageFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:73` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/detailFundInvestmentMeeting` | 接口名：`基金投委会详情` | 函数：`detailFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:81` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /meetingDetail/deleteFundInvestmentMeeting` | 接口名：`删除基金投委会` | 函数：`deleteFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:89` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /meetingDetail/addPartyMeeting` | 接口名：`保存党委会` | 函数：`addCpMeeting` | API文件：`src/api/ei-web/projPart.js:1037` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/partyMeetingPage` | 接口名：`党委会分页` | 函数：`partyMeetinglist` | API文件：`src/api/ei-web/projPart.js:1061` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/detailPartyMeetResolution` | 接口名：`党委会详情` | 函数：`detailPartyMeetResolution` | API文件：`src/api/ei-web/projPart.js:1084` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addPreMeeting` | 接口名：`保存预审会` | 函数：`meetingDetailaddPreMeeting` | API文件：`src/api/ei-web/projPart.js:1112` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/preMeetinglist` | 接口名：`预审会列表` | 函数：`meetingDetailpreMeetinglist` | API文件：`src/api/ei-web/projPart.js:1399` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/deletePreMeeting/{param}` | 接口名：`删除预审会议` | 函数：`meetingDetaildeletePreMeeting` | API文件：`src/api/ei-web/projPart.js:1406` | 来源组件：`src/api/ei-web/projPart.js`

### 专家评审
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业投决会
- 组件文件：`src/views/projPart/projInveVoteMeeting/index.vue`, `src/views/projPart/projInveVoteMeeting/components/update.vue`, `src/api/ei-web/common.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`、`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/projMeetingDetail` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /meetingDetail/addProjDecisionMeeting` | 接口名：`保存项目投决会` | 函数：`meetingDetailaddProjDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1167` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 所属企业党组织会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业总经办会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业董事会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本投审会
- 组件文件：`src/views/projPart/projInveVoteMeeting/index.vue`, `src/views/projPart/projInveVoteMeeting/components/update.vue`, `src/api/ei-web/common.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`、`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/projMeetingDetail` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /meetingDetail/addProjDecisionMeeting` | 接口名：`保存项目投决会` | 函数：`meetingDetailaddProjDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1167` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 资本党委会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本总经办会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本战略委员
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本董事会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 估值备案
- 组件文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`
- `POST /projValuationFiling/list` | 接口名：`项目估值备案列表` | 函数：`list` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java:52` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`
- `GET /projValuationFiling/detail/{id}` | 接口名：`获取项目估值备案详细信息` | 函数：`detail` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java:72` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`
- `POST /projValuationFiling/save` | 接口名：`保存项目估值备案` | 函数：`save` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java:88` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`
- `POST /projValuationFiling/update` | 接口名：`更新项目估值备案` | 函数：`update` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java:117` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`
- `GET /projValuationFiling/delete/{id}` | 接口名：`删除项目估值备案` | 函数：`delete` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java:131` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/TzTProjValuationFilingController.java`

### 决策备案
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `src/views/projPart/projAssetsRecord/index.vue`, `src/views/projPart/projAssetsRecord/components/form.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /assetsRecord/list` | 接口名：`列表市国资委备案` | 函数：`assetsRecordList` | API文件：`src/api/ei-web/businessView.js:736` | 来源组件：`src/views/projPart/projAssetsRecord/index.vue`
- `DELETE /assetsRecord/delete/{param}` | 接口名：`删除` | 函数：`assetsRecordDelete` | API文件：`src/api/ei-web/businessView.js:759` | 来源组件：`src/views/projPart/projAssetsRecord/index.vue`
- `GET /assetsRecord/detail/{param}` | 接口名：`获取详情` | 函数：`assetsRecordDetail` | API文件：`src/api/ei-web/businessView.js:744` | 来源组件：`src/views/projPart/projAssetsRecord/components/form.vue`
- `POST /assetsRecord/save` | 接口名：`保存` | 函数：`assetsRecordSave` | API文件：`src/api/ei-web/businessView.js:751` | 来源组件：`src/views/projPart/projAssetsRecord/components/form.vue`

### 基金投决会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 协议签订
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/hostoryList.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue`, `src/api/ei-web/common.js`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue`
- `DELETE /contractFile/deleteAggree/{param}` | 接口名：`删除投资协议数据表` | 函数：`contractFiledeleteAggree` | API文件：`src/api/ei-web/projPart.js:845` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`
- `GET /contractFile/detail/{param}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`
- `GET /contractFile/getCode` | 接口名：`获取协议编码` | 函数：`contractFilegetCode` | API文件：`src/api/ei-web/projPart.js:888` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`
- `POST /contractFile/addAggree` | 接口名：`新增投资协议` | 函数：`addAggree` | API文件：`src/api/ei-web/projPart.js:896` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 项目出资
- 组件文件：`src/views/projPart/Contributions/index.vue`, `src/views/projPart/Contributions/components/update.vue`, `src/views/projPart/Contributions/components/updatedetail.vue`, `src/views/projPart/Contributions/components/Select.vue`, `src/api/ei-web/common.js`
- `POST /payment/listProj` | 接口名：`基金投资支付列表` | 函数：`paymentlistProj` | API文件：`src/api/zijijin/index.js:191` | 来源组件：`src/views/projPart/Contributions/index.vue`
- `DELETE /payment/delete/{param}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentdelete` | API文件：`src/api/zijijin/index.js:390` | 来源组件：`src/views/projPart/Contributions/index.vue`
- `GET /payment/detailFund/{param}` | 接口名：`基金/项目投资支付详情` | 函数：`paymentdetailFund` | API文件：`src/api/ei-web/projPart.js:99` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `GET /payment/contractInitDetail` | 接口名：`新增基金详情-出资初始化数据` | 函数：`contractInitDetail` | API文件：`src/api/ei-web/projPart.js:1209` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `POST /payment/addProj` | 接口名：`投资支付新增` | 函数：`paymentaddProj` | API文件：`src/api/ei-web/projPart.js:1202` | 来源组件：`src/views/projPart/Contributions/components/update.vue`
- `POST /bank/list` | 接口名：`银行信息表列表` | 函数：`bankList` | API文件：`src/api/ei-web/accountInfo.js:3` | 来源组件：`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `POST /payment/addFund` | 接口名：`投资支付新增` | 函数：`paymentaddFund` | API文件：`src/api/ei-web/projPart.js:1195` | 来源组件：`src/views/projPart/Contributions/components/updatedetail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 文件库
- 未在对应组件文件中识别到直接 import 的 `src/api` 接口。
