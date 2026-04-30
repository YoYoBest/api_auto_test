# 前端URL后端匹配（前端URL后端匹配接口清单）

## 说明
- 扫描 src/api 下所有前端接口定义，按 method + URL 归一化后匹配后端 controller。
- URL 归一化会去掉 `${api.urlApi}`、query 参数和模板变量；method 不确定时，如果后端路径唯一也视为匹配成功。
- 只有能在后端 @RequestMapping/GetMapping/PostMapping 等路径中找到，并且能回填 @ApiOperation(value) 的接口会输出。
- 后端 @Api(tags) 只用于匹配和补充定位；能定位到页面时，追加到对应一级模块和页面二级模块中。

## 入口文件
- `src/api`

## 模块接口

### 数据大屏
- 组件文件：`src/api/daping.js`
- `POST /dataScreen/businessIndicators` | 接口名：`关键经营指标接口` | 函数：`getBusinessIndicators` | API文件：`src/api/daping.js:4` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundBenefit` | 接口名：`基金效益指标` | 函数：`getFundBenefit` | API文件：`src/api/daping.js:13` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundBuildInfo` | 接口名：`基金设立情况` | 函数：`getFundBuildInfo` | API文件：`src/api/daping.js:22` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundConstitute` | 接口名：`基金资金构成` | 函数：`getFundConstitute` | API文件：`src/api/daping.js:31` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundOperateList` | 接口名：`基金运营情况-柱状图` | 函数：`getFundOperateList` | API文件：`src/api/daping.js:40` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projRegionList` | 接口名：`项目地域分布` | 函数：`getProjRegionList` | API文件：`src/api/daping.js:49` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projEarningsList` | 接口名：`项目收益情况` | 函数：`getProjEarningsList` | API文件：`src/api/daping.js:58` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projBusinessList` | 接口名：`项目行业分布` | 函数：`getProjBusinessList` | API文件：`src/api/daping.js:67` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getProjPhaseList` | API文件：`src/api/daping.js:76` | 来源组件：`src/api/daping.js`

### 投资信息接口
- 组件文件：`src/api/ei-web/McInfo.js`, `src/api/ei-web/afterVote.js`, `src/api/ei-web/common.js`, `src/api/ei-web/externalProj.js`, `src/api/ei-web/projPart.js`, `src/api/ei-web/reinvestment.js`, `src/api/ei-web/resourcePool.js`, `src/api/home.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/report.js`, `src/api/zijijin/index.js`
- `POST /proj/directList` | 接口名：`外部直投项目列表` | 函数：`directList` | API文件：`src/api/ei-web/externalProj.js:3` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/addStock` | 接口名：`外部新增股权项目` | 函数：`addStock` | API文件：`src/api/ei-web/externalProj.js:17` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /proj/stockDetail` | 接口名：`外部股权项目详情` | 函数：`stockDetail` | API文件：`src/api/ei-web/externalProj.js:30` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/addSubFund` | 接口名：`外部新增子基金项目` | 函数：`addSubFund` | API文件：`src/api/ei-web/externalProj.js:37` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/investAfterProjList` | 接口名：`基金投后项目清单列表` | 函数：`projinvestAfterProjList` | API文件：`src/api/ei-web/projPart.js:85` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/investProjDetail/{param}` | 接口名：`参股基金已投项目清单详情` | 函数：`projinvestProjDetail` | API文件：`src/api/ei-web/projPart.js:163` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/list` | 接口名：`项目列表` | 函数：`projlist` | API文件：`src/api/ei-web/projPart.js:1076` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /proj/saveInvestProj` | 接口名：`保存参股基金已投项目清单` | 函数：`projsaveInvestProj` | API文件：`src/api/ei-web/projPart.js:1288` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/getUID` | 接口名：`项目id获取接口` | 函数：`getUID` | API文件：`src/api/ei-web/reinvestment.js:95` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /proj/deleteIds` | 接口名：`删除项目信息` | 函数：`delSubProj` | API文件：`src/api/ei-web/reinvestment.js:108` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /proj/resourcePool` | 接口名：`资源池列表` | 函数：`ProjectListData` | API文件：`src/api/ei-web/resourcePool.js:11` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /proj/resourcePoolExport` | 接口名：`资源池列表导出` | 函数：`exportInfo` | API文件：`src/api/ei-web/resourcePool.js:66` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET /proj/projCode` | 接口名：`项目编码获取` | 函数：`getProjCode` | API文件：`src/api/ei-web/resourcePool.js:141` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /proj/inProcessList` | 接口名：`推进中项目列表` | 函数：`GetInProcessList` | API文件：`src/api/home.js:4` | 来源组件：`src/api/home.js`、`src/api/report.js`
- `POST /proj/inProcessListExport` | 接口名：`推进中项目导出` | 函数：`InProcessListExport` | API文件：`src/api/home.js:13` | 来源组件：`src/api/home.js`
- `POST /proj/enterpriseList` | 接口名：`企业维度列表` | 函数：`projenterpriseList` | API文件：`src/api/project/index.js:31` | 来源组件：`src/api/project/index.js`
- `GET /proj/companyHeadInfo` | 接口名：`获取企业维度头部信息` | 函数：`companyHeadInfo` | API文件：`src/api/project/index.js:95` | 来源组件：`src/api/project/index.js`
- `GET /proj/managerList` | 接口名：`项目经理查询` | 函数：`getManagerList` | API文件：`src/api/report.js:423` | 来源组件：`src/api/report.js`
- `POST /proj/investProjList` | 接口名：`基金已投项目清单列表` | 函数：`projinvestProjList` | API文件：`src/api/zijijin/index.js:263` | 来源组件：`src/api/zijijin/index.js`
- `POST /proj/investHoldProjList` | 接口名：`控股基金已投项目清单` | 函数：`projinvestHoldProjList` | API文件：`src/api/zijijin/index.js:270` | 来源组件：`src/api/zijijin/index.js`
- `GET /proj/investProjDelete/{param}` | 接口名：`参股基金已投项目清单删除` | 函数：`projinvestProjDelete` | API文件：`src/api/zijijin/index.js:438` | 来源组件：`src/api/zijijin/index.js`

### 项目合同文件
- 组件文件：`src/api/ei-web/afterVote.js`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /contractFile/updateFlow` | 接口名：`流程中更新` | 函数：`contractFileUpdateFlow` | API文件：`src/api/ei-web/common.js:118` | 来源组件：`src/api/ei-web/common.js`
- `GET /dispatch/listCompany` | 接口名：`获取基金和管理人公司数据` | 函数：`dispatchListCompany` | API文件：`src/api/ei-web/projPart.js:920` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projContractFile/detainfo/{param}` | 接口名：`详情` | 函数：`projContractFileDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:724` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /contractFile/listByProjObject` | 接口名：`退出执行协议查询接口` | 函数：`contractFilelistByProjObject` | API文件：`src/api/project/index.js:24` | 来源组件：`src/api/project/index.js`
- `POST /contractFile/list` | 接口名：`项目合同文件信息列表` | 函数：`contractFileList` | API文件：`src/api/project/index.js:169` | 来源组件：`src/api/project/index.js`、`src/api/zijijin/index.js`
- `DELETE /contractFile/delete/{param}` | 接口名：`删除项目合同文件信息` | 函数：`contractFileDel` | API文件：`src/api/project/index.js:198` | 来源组件：`src/api/project/index.js`、`src/api/zijijin/index.js`
- `POST /contractFile/contractQuery` | 接口名：`基金合同投资子基金综合查询` | 函数：`contractQuery` | API文件：`src/api/zijijin/index.js:661` | 来源组件：`src/api/zijijin/index.js`
- `POST /contractFile/contractQueryExport` | 接口名：`基金合同投资子基金综合查询导出` | 函数：`contractQueryExport` | API文件：`src/api/zijijin/index.js:669` | 来源组件：`src/api/zijijin/index.js`

### 企业详情页面产权树（股权结构图）
- 组件文件：`src/api/ei-web/businessView.js`
- `GET /projectPC/GetCompanyEquityShareMap` | 接口名：`通过企业ID获取股权穿透图` | 函数：`getCompanyEquityShareMap` | API文件：`src/api/ei-web/businessView.js:53` | 来源组件：`src/api/ei-web/businessView.js`

### 直投项目-企业维度
- 组件文件：`src/api/ei-web/businessView.js`
- `GET /entInfoDetail` | 接口名：`获取企业+项目基本信息` | 函数：`entInfoDetail` | API文件：`src/api/ei-web/businessView.js:78` | 来源组件：`src/api/ei-web/businessView.js`

### 股权投
- 组件文件：`src/api/ei-web/businessView.js`
- `POST /enteMFina/enteMFinaInfoForChart` | 接口名：`财务-统计图` | 函数：`enteMFinaInfoForChartNew` | API文件：`src/api/ei-web/businessView.js:690` | 来源组件：`src/api/ei-web/businessView.js`

### 会议记录
- 组件文件：`src/api/ei-web/businessView.js`
- `POST /meetingRecord/list` | 接口名：`列表` | 函数：`meetingRecordList` | API文件：`src/api/ei-web/businessView.js:706` | 来源组件：`src/api/ei-web/businessView.js`
- `POST /meetingRecord/save` | 接口名：`保存` | 函数：`meetingRecordSave` | API文件：`src/api/ei-web/businessView.js:714` | 来源组件：`src/api/ei-web/businessView.js`
- `GET /meetingRecord/detail/{param}` | 接口名：`获取详情` | 函数：`meetingRecordDetail` | API文件：`src/api/ei-web/businessView.js:722` | 来源组件：`src/api/ei-web/businessView.js`
- `DELETE /meetingRecord/delete/{param}` | 接口名：`删除` | 函数：`meetingRecordDelete` | API文件：`src/api/ei-web/businessView.js:729` | 来源组件：`src/api/ei-web/businessView.js`

### 投票
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/investMeeting.js`, `src/api/jincai/fundPlat/apiServer.js`
- `GET /commTvoteMag/detailsList` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/api/ei-web/common.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST /commTvoteMag/add` | 接口名：`投委会投票人员新增` | 函数：`commTvoteMagAdd` | API文件：`src/api/ei-web/common.js:94` | 来源组件：`src/api/ei-web/common.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /commTvoteMag/details` | 接口名：`投票详情` | 函数：`investList` | API文件：`src/api/ei-web/investMeeting.js:85` | 来源组件：`src/api/ei-web/investMeeting.js`
- `POST /commTvoteMag/update` | 接口名：`人员投票汇总投票结果` | 函数：`investSumUpd` | API文件：`src/api/ei-web/investMeeting.js:97` | 来源组件：`src/api/ei-web/investMeeting.js`、`src/api/jincai/fundPlat/apiServer.js`

### 人员投票
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/investMeeting.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /commTvoters/update` | 接口名：`人员投票,或者代投` | 函数：`commTvoteMagUpdate` | API文件：`src/api/ei-web/common.js:102` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/investMeeting.js`、`src/api/jincai/fundPlat/apiServer.js`

### 投资基金三会事项信息/重大事项
- 组件文件：`src/api/ei-web/common.js`, `src/api/zijijin/index.js`
- `POST /threeMeeting/updateFlow` | 接口名：`流程中更新` | 函数：`threeMeetingUpdateFlow` | API文件：`src/api/ei-web/common.js:126` | 来源组件：`src/api/ei-web/common.js`
- `POST /threeMeeting/list` | 接口名：`投资基金三会事项信息/重大事项列表` | 函数：`threeMeetingList` | API文件：`src/api/zijijin/index.js:593` | 来源组件：`src/api/zijijin/index.js`
- `POST /threeMeeting/add` | 接口名：`新增投资基金三会事项信息/重大事项` | 函数：`threeMeetingSave` | API文件：`src/api/zijijin/index.js:602` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /threeMeeting/delete/{param}` | 接口名：`删除投资基金三会事项信息/重大事项` | 函数：`threeMeetingDelete` | API文件：`src/api/zijijin/index.js:611` | 来源组件：`src/api/zijijin/index.js`
- `GET /threeMeeting/detail/{param}` | 接口名：`获取投资基金三会事项信息/重大事项详情` | 函数：`threeMeetingDetail` | API文件：`src/api/zijijin/index.js:619` | 来源组件：`src/api/zijijin/index.js`
- `POST /threeMeeting/threeMeetingQuery` | 接口名：`重大事项投资子基金综合查询` | 函数：`threeMeetingQuery` | API文件：`src/api/zijijin/index.js:697` | 来源组件：`src/api/zijijin/index.js`
- `POST /threeMeeting/threeMeetingQueryExport` | 接口名：`重大事项投资子基金综合查询导出` | 函数：`threeMeetingQueryExport` | API文件：`src/api/zijijin/index.js:706` | 来源组件：`src/api/zijijin/index.js`

### 查询地区
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/inveManage.js`, `src/api/jincai/apiServer.js`
- `GET /location/getList` | 接口名：`查询地区拉款` | 函数：`queryLocation` | API文件：`src/api/ei-web/common.js:144` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`

### 投资支付表（四合一）
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/ei-web/payment.js`, `src/api/ei-web/projPart.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /payment/list` | 接口名：`投资支付表（四合一）列表` | 函数：`list` | API文件：`src/api/ei-web/payment.js:3` | 来源组件：`src/api/ei-web/payment.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /payment/detail/{param}` | 接口名：`获取投资支付表（四合一）详情` | 函数：`detail` | API文件：`src/api/ei-web/payment.js:19` | 来源组件：`src/api/ei-web/payment.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /payment/contractDetail/{param}` | 接口名：`获取最新一条协议的明细` | 函数：`paymentcontractDetail` | API文件：`src/api/project/index.js:176` | 来源组件：`src/api/project/index.js`
- `POST /payment/getAccounts` | 接口名：`获取项目主体资金确认` | 函数：`paymentgetAccounts` | API文件：`src/api/project/index.js:182` | 来源组件：`src/api/project/index.js`

### 退出执行
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /projReceiptQuit/detail/{param}` | 接口名：`获取退出执行详细信息` | 函数：`projReceiptQuitdetail` | API文件：`src/api/ei-web/projPart.js:1327` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/getInveAmount` | 接口名：`获取投资金额（万元）` | 函数：`projReceiptQuitgetInveAmount` | API文件：`src/api/ei-web/projPart.js:1333` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/save` | 接口名：`保存退出执行` | 函数：`projReceiptQuitsave` | API文件：`src/api/ei-web/projPart.js:1359` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/list` | 接口名：`退出执行列表` | 函数：`projReceiptQuitlist` | API文件：`src/api/zijijin/index.js:298` | 来源组件：`src/api/zijijin/index.js`

### 定期分析报告
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`, `src/api/zijijin/index.js`
- `POST /epValueRpt/rptQuery` | 接口名：`定期分析报告投资子基金综合查询` | 函数：`rptQuery` | API文件：`src/api/zijijin/index.js:679` | 来源组件：`src/api/zijijin/index.js`
- `POST /epValueRpt/rptQueryExport` | 接口名：`定期分析报告综合查询投资子基金导出` | 函数：`rptQueryExport` | API文件：`src/api/zijijin/index.js:687` | 来源组件：`src/api/zijijin/index.js`

### 信息披露
- 组件文件：`src/api/ei-web/infoDisclosure.js`
- `POST /disclosure/list` | 接口名：`信息披露列表` | 函数：`projInfoDisclosureList` | API文件：`src/api/ei-web/infoDisclosure.js:4` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `PUT /disclosure/uploderFinal` | 接口名：`上传终版文件` | 函数：`disclosureUpload` | API文件：`src/api/ei-web/infoDisclosure.js:42` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadSeasonReport` | 接口名：`重新生成基金业协会季度模板` | 函数：`reportOne` | API文件：`src/api/ei-web/infoDisclosure.js:50` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadYearReport` | 接口名：`重新生成每年度基金信披露报告` | 函数：`reportTwo` | API文件：`src/api/ei-web/infoDisclosure.js:58` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadHalfYearReport` | 接口名：`重新生成每半年度基金信披模板` | 函数：`reportThree` | API文件：`src/api/ei-web/infoDisclosure.js:66` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadQuarterlyReport` | 接口名：`重新生成季度信息披露报告` | 函数：`reportFive` | API文件：`src/api/ei-web/infoDisclosure.js:74` | 来源组件：`src/api/ei-web/infoDisclosure.js`

### 查询出资人接口
- 组件文件：`src/api/ei-web/inveManage.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`
- `GET /inveInfo/detail/{param}` | 接口名：`查询出资人详情` | 函数：`inveInfoDetail` | API文件：`src/api/ei-web/inveManage.js:12` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/add` | 接口名：`新增出资人信息` | 函数：`inveInfoAdd` | API文件：`src/api/ei-web/inveManage.js:19` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/update/{param}` | 接口名：`修改出资人信息` | 函数：`inveInfoUpdate` | API文件：`src/api/ei-web/inveManage.js:27` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/delate/{param}` | 接口名：`删除出资人信息` | 函数：`inveInfoDel` | API文件：`src/api/ei-web/inveManage.js:35` | 来源组件：`src/api/ei-web/inveManage.js`
- `POST /inveInfo/check` | 接口名：`检查出资人是否存在` | 函数：`inveInfoCheck` | API文件：`src/api/ei-web/inveManage.js:48` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `GET /inveInfo/getList` | 接口名：`查询出资人接口下拉框` | 函数：`inveInfoList` | API文件：`src/api/eid-web/request.js:121` | 来源组件：`src/api/eid-web/request.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`

### 尽调机构
- 组件文件：`src/api/ei-web/partnerInstitutions.js`, `src/api/ei-web/surveyPlan.js`, `src/api/jincai/basicManagement/apiServer.js`
- `POST /cooOrg/list` | 接口名：`尽调机构列表` | 函数：`cooOrgList` | API文件：`src/api/ei-web/partnerInstitutions.js:3` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/ei-web/surveyPlan.js`
- `POST /cooOrg/add` | 接口名：`新增合作方机构库` | 函数：`cooOrgAdd` | API文件：`src/api/ei-web/partnerInstitutions.js:11` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `POST /cooOrg/update` | 接口名：`更新合作方机构库` | 函数：`cooOrgUpdate` | API文件：`src/api/ei-web/partnerInstitutions.js:20` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `GET /cooOrg/detail` | 接口名：`获取合作方机构库详细信息` | 函数：`cooOrgDetail` | API文件：`src/api/ei-web/partnerInstitutions.js:28` | 来源组件：`src/api/ei-web/partnerInstitutions.js`
- `GET /cooOrg/delete` | 接口名：`删除合作方机构库` | 函数：`cooOrgDel` | API文件：`src/api/ei-web/partnerInstitutions.js:36` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `GET /cooOrg/list` | 接口名：`尽调机构列表` | 函数：`cooOrgList` | API文件：`src/api/jincai/basicManagement/apiServer.js:139` | 来源组件：`src/api/jincai/basicManagement/apiServer.js`

### 投委会意见反馈
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /inveMeetingOpinion/add` | 接口名：`保存投委会意见反馈` | 函数：`inveMeetingOpinionadd` | API文件：`src/api/ei-web/projPart.js:64` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /inveMeetingOpinionAfter/add` | 接口名：`保存投委会意见反馈` | 函数：`inveMeetingOpinionaddAfter` | API文件：`src/api/ei-web/projPart.js:71` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /inveMeetingOpinion/detail` | 接口名：`获取投委会意见反馈详细信息` | 函数：`inveMeetingOpiniondetail` | API文件：`src/api/ei-web/projPart.js:219` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /inveMeetingOpinionAfter/detail` | 接口名：`获取投委会意见反馈详细信息` | 函数：`inveMeetingOpiniondetailAfter` | API文件：`src/api/ei-web/projPart.js:225` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /inveMeetingOpinion/list` | 接口名：`投委会意见反馈列表` | 函数：`inveMeetingOpinionlist` | API文件：`src/api/zijijin/index.js:333` | 来源组件：`src/api/zijijin/index.js`
- `POST /inveMeetingOpinionAfter/list` | 接口名：`投委会意见反馈列表` | 函数：`inveMeetingOpinionlistAfter` | API文件：`src/api/zijijin/index.js:340` | 来源组件：`src/api/zijijin/index.js`
- `GET /inveMeetingOpinionAfter/delete/{param}` | 接口名：`删除投委会意见反馈` | 函数：`inveMeetingOpiniondeleteAfter` | API文件：`src/api/zijijin/index.js:474` | 来源组件：`src/api/zijijin/index.js`
- `GET /inveMeetingOpinion/delete/{param}` | 接口名：`删除投委会意见反馈` | 函数：`inveMeetingOpiniondelete` | API文件：`src/api/zijijin/index.js:480` | 来源组件：`src/api/zijijin/index.js`

### 基金管理费
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /managementFee/detail/{param}` | 接口名：`获取基金管理费详情` | 函数：`managementFeedetail` | API文件：`src/api/ei-web/projPart.js:151` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /managementFee/add` | 接口名：`基金管理费新增` | 函数：`managementFeeadd` | API文件：`src/api/ei-web/projPart.js:1217` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /managementFee/list` | 接口名：`基金管理费列表` | 函数：`managementFeelist` | API文件：`src/api/zijijin/index.js:198` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /managementFee/delete/{param}` | 接口名：`删除` | 函数：`managementFeedelete` | API文件：`src/api/zijijin/index.js:402` | 来源组件：`src/api/zijijin/index.js`

### 会议管理
- 组件文件：`src/api/ei-web/projPart.js`
- `DELETE /investMeeting/delete/{param}` | 接口名：`会议管理删除` | 函数：`investMeetingDelete` | API文件：`src/api/ei-web/projPart.js:275` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /investMeeting/list` | 接口名：`会议管理列表` | 函数：`investMeetinglist` | API文件：`src/api/ei-web/projPart.js:808` | 来源组件：`src/api/ei-web/projPart.js`

### 股权投资项目审批
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /meetingDetailTerms/detail` | 接口名：`获取股权投资项目审批详细信息` | 函数：`meetingDetailTermsdetail` | API文件：`src/api/ei-web/projPart.js:207` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetailTerms/add` | 接口名：`保存股权投资项目审批` | 函数：`meetingDetailTermsadd` | API文件：`src/api/ei-web/projPart.js:1419` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetailTerms/list` | 接口名：`股权投资项目审批列表` | 函数：`meetingDetailTermslist` | API文件：`src/api/zijijin/index.js:326` | 来源组件：`src/api/zijijin/index.js`
- `GET /meetingDetailTerms/delete/{param}` | 接口名：`删除股权投资项目审批` | 函数：`meetingDetailTermsdelete` | API文件：`src/api/zijijin/index.js:468` | 来源组件：`src/api/zijijin/index.js`

### 会议管理-会议结果-会议结果录入
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /investMeetingDetailResult/detail` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`meetingDetaildetail1` | API文件：`src/api/ei-web/projPart.js:258` | 来源组件：`src/api/ei-web/projPart.js`

### 投资资金支付
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /paymentRequest/saveInveMoney` | 接口名：`项目投管-新增出资` | 函数：`saveInveMoney` | API文件：`src/api/ei-web/projPart.js:353` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/delete` | 接口名：`基金出资删除` | 函数：`deleteInveMoney` | API文件：`src/api/ei-web/projPart.js:362` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/detaiInfo/{param}` | 接口名：`查询投资款拨付记录详情` | 函数：`detaiInfoInveMoney` | API文件：`src/api/ei-web/projPart.js:370` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST /paymentRequest/add` | 接口名：`新增投资款拨付` | 函数：`paymentRequestAdd` | API文件：`src/api/jincai/apiServer.js:808` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/addInfo` | 接口名：`新增投资款拨付带出初始值` | 函数：`paymentRequestAddInfo` | API文件：`src/api/jincai/apiServer.js:824` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST /paymentRequest/update/{param}` | 接口名：`修改` | 函数：`paymentRequestUpdate` | API文件：`src/api/jincai/apiServer.js:832` | 来源组件：`src/api/jincai/apiServer.js`
- `GET /fundShare/startWork` | 接口名：`财务发起流程` | 函数：`fundShareInfoStartWork` | API文件：`src/api/jincai/fundPlat/apiServer.js:816` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/getProjInfo` | 接口名：`投管流程出资-带出初始值` | 函数：`paymentRequestGetProjInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:1478` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET /xjl/check/{param}` | 接口名：`投管流程出资-查看列表是否有审核中的数据` | 函数：`xjlCheck` | API文件：`src/api/jincai/fundPlat/apiServer.js:1804` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 现金流台账管理（三合一）
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/ei-web/resourcePool.js`, `src/api/jincai/apiServer.js`, `src/api/mujijin/index.js`
- `GET /projectRegister/listCost` | 接口名：`项目费用登记列表` | 函数：`projectRegisterList` | API文件：`src/api/ei-web/projPart.js:999` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /projectRegister/delete/{param}` | 接口名：`删除项目费用登记` | 函数：`deleteProjectRegister` | API文件：`src/api/ei-web/projPart.js:1007` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projectRegister/addCost` | 接口名：`项目费用登记新增` | 函数：`addCost` | API文件：`src/api/ei-web/projPart.js:1014` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projectRegister/detail/{param}` | 接口名：`获取项目费用登记详情` | 函数：`detailProjectRegister` | API文件：`src/api/ei-web/projPart.js:1022` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projectRegister/updateCost` | 接口名：`项目费用登记更新` | 函数：`updateProjectRegister` | API文件：`src/api/ei-web/projPart.js:1029` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /ledgerMag/fundCashFlowExport` | 接口名：`基金现金流汇总列表导出` | 函数：`ledgerMagfundCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:88` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /ledgerMag/projCashFlowExport` | 接口名：`项目现金流汇总列表导出` | 函数：`ledgerMagprojCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:99` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /ledgerMag/investCashFlowExport` | 接口名：`投资人现金流汇总列表导出` | 函数：`ledgerMaginvestCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:110` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET /ledgerMag/delete/{param}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`cashFlowDel` | API文件：`src/api/jincai/apiServer.js:421` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /ledgerMag/fundCashFlow` | 接口名：`基金现金流汇总列表` | 函数：`ledgerMagfundCashFlow` | API文件：`src/api/mujijin/index.js:35` | 来源组件：`src/api/mujijin/index.js`
- `POST /ledgerMag/projCashFlow` | 接口名：`项目现金流汇总列表` | 函数：`ledgerMagprojCashFlow` | API文件：`src/api/mujijin/index.js:49` | 来源组件：`src/api/mujijin/index.js`
- `POST /ledgerMag/investCashFlow` | 接口名：`投资人现金流汇总列表` | 函数：`ledgerMaginvestCashFlow` | API文件：`src/api/mujijin/index.js:56` | 来源组件：`src/api/mujijin/index.js`
- `POST /ledgerMag/delete/{param}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`deleteCashFlowDetail` | API文件：`src/api/mujijin/index.js:152` | 来源组件：`src/api/mujijin/index.js`
- `GET /projectRegister/ledgerMagChart/{param}` | 接口名：`现金流图表` | 函数：`ledgerMagAppChart` | API文件：`src/api/mujijin/index.js:169` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /ledgerMag/delete/{param}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`ledgerMagdelete` | API文件：`src/api/mujijin/index.js:317` | 来源组件：`src/api/mujijin/index.js`

### 流程中会议信息更新
- 组件文件：`src/api/ei-web/projPart.js`
- `POST /proceeeMeetingUpdate/add` | 接口名：`会议管理新增` | 函数：`proceeeMeetingUpdateadd` | API文件：`src/api/ei-web/projPart.js:1126` | 来源组件：`src/api/ei-web/projPart.js`

### 基金清算和分配
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /allocation/addLiquidation` | 接口名：`新增基金清算` | 函数：`allocationaddLiquidation` | API文件：`src/api/ei-web/projPart.js:1253` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /allocation/detailLiquidation/{param}` | 接口名：`获取基金清算详情` | 函数：`allocationdetailLiquidation` | API文件：`src/api/ei-web/projPart.js:1320` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /allocation/list` | 接口名：`基金分配列表` | 函数：`allocationlist` | API文件：`src/api/zijijin/index.js:212` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /allocation/delete/{param}` | 接口名：`删除资金清算台账` | 函数：`allocationdelete` | API文件：`src/api/zijijin/index.js:408` | 来源组件：`src/api/zijijin/index.js`

### 项目评级
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /projGrade/detail/{param}` | 接口名：`获取项目评级详细信息` | 函数：`projGradedetail` | API文件：`src/api/ei-web/projPart.js:1340` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projGrade/save` | 接口名：`保存项目评级` | 函数：`projGradesave` | API文件：`src/api/ei-web/projPart.js:1366` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projGrade/list` | 接口名：`项目评级列表` | 函数：`projGradelist` | API文件：`src/api/zijijin/index.js:305` | 来源组件：`src/api/zijijin/index.js`
- `GET /projGrade/delete/{param}` | 接口名：`删除项目评级详细信息` | 函数：`projGradedetail` | API文件：`src/api/zijijin/index.js:456` | 来源组件：`src/api/zijijin/index.js`

### 基金注销
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/project/index.js`
- `GET /projStop/detail/{param}` | 接口名：`获取基金注销详细信息` | 函数：`projStopdetail` | API文件：`src/api/ei-web/projPart.js:1380` | 来源组件：`src/api/ei-web/projPart.js`

### 企业人事信息
- 组件文件：`src/api/ei-web/projPart.js`
- `POST /employee/list` | 接口名：`企业人事信息表列表` | 函数：`employeelist` | API文件：`src/api/ei-web/projPart.js:1803` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /employee/add` | 接口名：`新增企业人事信息表` | 函数：`employeeadd` | API文件：`src/api/ei-web/projPart.js:1812` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /employee/detail/{param}` | 接口名：`获取企业人事信息表详情` | 函数：`employeedetail` | API文件：`src/api/ei-web/projPart.js:1819` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /employee/delete/{param}` | 接口名：`删除企业人事信息表` | 函数：`employeeDelete` | API文件：`src/api/ei-web/projPart.js:1827` | 来源组件：`src/api/ei-web/projPart.js`

### 任务执行情况
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /projectdebriefing/{param}` | 接口名：`获取详情` | 函数：`projProcessDetail` | API文件：`src/api/ei-web/projPart.js:1853` | 来源组件：`src/api/ei-web/projPart.js`

### 项目返投信息
- 组件文件：`src/api/ei-web/reinvestment.js`, `src/api/ei-web/resourcePool.js`, `src/api/ei-web/taskFill.js`, `src/api/project/index.js`
- `POST /back/returnProjList` | 接口名：`项目返投信息表列表` | 函数：`returnProjList` | API文件：`src/api/ei-web/reinvestment.js:17` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /back/addReturnProj` | 接口名：`新增返投项目` | 函数：`addReturnProj` | API文件：`src/api/ei-web/reinvestment.js:24` | 来源组件：`src/api/ei-web/reinvestment.js`
- `DELETE /back/delete/{param}` | 接口名：`删除项目返投信息表` | 函数：`delReturnProj` | API文件：`src/api/ei-web/reinvestment.js:31` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /back/returnProjListExport` | 接口名：`返投项目列表导出` | 函数：`returnProjListExport` | API文件：`src/api/ei-web/reinvestment.js:44` | 来源组件：`src/api/ei-web/reinvestment.js`
- `GET /back/returnProjFillList` | 接口名：`返投认定项目列表` | 函数：`returnProjFillList` | API文件：`src/api/ei-web/taskFill.js:49` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /back/projDetail` | 接口名：`项目详情` | 函数：`backProjDetail` | API文件：`src/api/project/index.js:68` | 来源组件：`src/api/project/index.js`

### 招商赋能
- 组件文件：`src/api/ei-web/reinvestment.js`
- `POST /event/list` | 接口名：`招商赋能数据表列表` | 函数：`eventList` | API文件：`src/api/ei-web/reinvestment.js:55` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /event/add` | 接口名：`新增招商赋能数据表` | 函数：`eventAdd` | API文件：`src/api/ei-web/reinvestment.js:62` | 来源组件：`src/api/ei-web/reinvestment.js`
- `DELETE /event/delete/{param}` | 接口名：`删除招商赋能数据表` | 函数：`eventDel` | API文件：`src/api/ei-web/reinvestment.js:69` | 来源组件：`src/api/ei-web/reinvestment.js`

### 创新基金统计分析
- 组件文件：`src/api/ei-web/reinvestment.js`, `src/api/ei-web/statisticalAnalysis.js`
- `POST /proj/subFundInveProj` | 接口名：`外部直投项目列表` | 函数：`subFundInveProj` | API文件：`src/api/ei-web/reinvestment.js:101` | 来源组件：`src/api/ei-web/reinvestment.js`、`src/api/ei-web/statisticalAnalysis.js`
- `GET /getExecleInfo` | 接口名：`子基金投项目导入` | 函数：`getExecleInfo` | API文件：`src/api/ei-web/reinvestment.js:115` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /fund/fundLedger` | 接口名：`创新基金总投资台账` | 函数：`fundFundLedger` | API文件：`src/api/ei-web/statisticalAnalysis.js:43` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/fundLedgerExport` | 接口名：`创新基金总投资台账导出` | 函数：`fundFundLedgerExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:50` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /fund/cloumList` | 接口名：`查询创新基金累计动态列` | 函数：`fundCloumList` | API文件：`src/api/ei-web/statisticalAnalysis.js:66` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/fundTotalInve` | 接口名：`创新基金累计出资统计` | 函数：`fundFundTotalInve` | API文件：`src/api/ei-web/statisticalAnalysis.js:78` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /fund/fundTotalInveExport` | 接口名：`创新基金累计出资统计导出` | 函数：`fundFundTotalInveExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:91` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/inveOutProj` | 接口名：`穿透各创新基金被投股权项目清单` | 函数：`fundInveOutProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:108` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/inveOutProjExport` | 接口名：`穿透各创新基金被投股权项目清单` | 函数：`fundInveOutProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:115` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/subFundProj` | 接口名：`穿透各创新基金被投子基金项目清单` | 函数：`innovationSubFundProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:131` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/subFundProjExport` | 接口名：`穿透各创新基金被投子基金项目清单` | 函数：`innovationSubFundProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:138` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /proj/subFundInveProjExport` | 接口名：`穿透创新基金母基金被投子基金投项目清单` | 函数：`projSubFundInveProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:161` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/landingProj` | 接口名：`已落地招商引资项目统计表` | 函数：`innovationLandingProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:177` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/landingProjExport` | 接口名：`已落地招商引资项目统计表导出` | 函数：`innovationLandingProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:185` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/confirmPromotion` | 接口名：`确认投促考核` | 函数：`innovationConfirmPromotion` | API文件：`src/api/ei-web/statisticalAnalysis.js:202` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/confirmEntered` | 接口名：`确认录入投促系统` | 函数：`innovationConfirmEntered` | API文件：`src/api/ei-web/statisticalAnalysis.js:210` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/intentionProj` | 接口名：`意向招商引资项目统计表` | 函数：`innovationIntentionProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:223` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/intentionProjExport` | 接口名：`意向招商引资项目统计表导出` | 函数：`innovationIntentionProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:231` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /innovation/fundProjHistory` | 接口名：`创新基金重点项目推进表历史` | 函数：`fundProjHistory` | API文件：`src/api/ei-web/statisticalAnalysis.js:267` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`

### 任务管理
- 组件文件：`src/api/ei-web/taskFill.js`
- `POST /taskFill/list` | 接口名：`任务填报列表` | 函数：`taskList` | API文件：`src/api/ei-web/taskFill.js:3` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST /taskFill/add` | 接口名：`任务填报新增` | 函数：`taskAdd` | API文件：`src/api/ei-web/taskFill.js:10` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /taskFill/investProjList/{param}` | 接口名：`招商项目列表` | 函数：`investProjList` | API文件：`src/api/ei-web/taskFill.js:23` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /taskFill/complete` | 接口名：`任务填报完成` | 函数：`taskComplete` | API文件：`src/api/ei-web/taskFill.js:42` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST /taskFill/back` | 接口名：`任务填报退回` | 函数：`taskFillBack` | API文件：`src/api/ei-web/taskFill.js:56` | 来源组件：`src/api/ei-web/taskFill.js`

### 重点推进填报
- 组件文件：`src/api/ei-web/taskFill.js`
- `GET /focus/latest` | 接口名：`根据获取最新一条已填报的数据` | 函数：`focusLatest` | API文件：`src/api/ei-web/taskFill.js:36` | 来源组件：`src/api/ei-web/taskFill.js`

### 基金明细
- 组件文件：`src/api/eid-web/request.js`
- `POST /fundAccountDetail/save` | 接口名：`基金阶段` | 函数：`fundAccountDetailSave` | API文件：`src/api/eid-web/request.js:311` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAccountDetail/detainfo/{param}` | 接口名：`详情` | 函数：`fundAccountDetail` | API文件：`src/api/eid-web/request.js:320` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAccountList` | 接口名：`基金账户列表` | 函数：`fundAccountList` | API文件：`src/api/eid-web/request.js:328` | 来源组件：`src/api/eid-web/request.js`

### 合规点评
- 组件文件：`src/api/jincai/apiServer.js`
- `GET /FitList` | 接口名：`合规点评列表` | 函数：`getFitList` | API文件：`src/api/jincai/apiServer.js:78` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /saveFitInfo` | 接口名：`保存合规点评` | 函数：`saveFitInfo` | API文件：`src/api/jincai/apiServer.js:936` | 来源组件：`src/api/jincai/apiServer.js`

### 基金幕资明细
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/mujijin/fundRaise.js`
- `GET /fundShareItemList` | 接口名：`基金幕资明细列表` | 函数：`fundShareInfoListByFundId` | API文件：`src/api/jincai/apiServer.js:134` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /saveFundShareItem` | 接口名：`保存基金幕资明细信息` | 函数：`saveFundShareItem` | API文件：`src/api/jincai/apiServer.js:142` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /delateFundShareItem` | 接口名：`保存基金幕资明细信息` | 函数：`delateFundShareItem` | API文件：`src/api/jincai/apiServer.js:149` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /shareItem/list` | 接口名：`基金幕资明细列表` | 函数：`shareItemList` | API文件：`src/api/mujijin/fundRaise.js:5` | 来源组件：`src/api/mujijin/fundRaise.js`
- `POST /shareItem/add` | 接口名：`保存基金幕资明细信息` | 函数：`shareItemSave` | API文件：`src/api/mujijin/fundRaise.js:14` | 来源组件：`src/api/mujijin/fundRaise.js`
- `DELETE /shareItem/delete` | 接口名：`删除基金幕资明细信息` | 函数：`shareItemDel` | API文件：`src/api/mujijin/fundRaise.js:23` | 来源组件：`src/api/mujijin/fundRaise.js`
- `GET /shareItem/subList` | 接口名：`基金幕资明细列表` | 函数：`subList` | API文件：`src/api/mujijin/fundRaise.js:31` | 来源组件：`src/api/mujijin/fundRaise.js`

### 企查查-同步企业
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`, `src/api/qichacha/request.js`
- `GET /BPI/FUND/QCCDataGetDetailsByName` | 接口名：`南通紫琅企查查调用` | 函数：`QCCDataGetDetailsByName` | API文件：`src/api/jincai/apiServer.js:608` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/qichacha/request.js`
- `GET /BPI/FUND/updateEnteInfo` | 接口名：`企业信息一键更新` | 函数：`updateEnteInfo` | API文件：`src/api/mujijin/index.js:476` | 来源组件：`src/api/mujijin/index.js`

### 企业标签
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /label/saveEntItem` | 接口名：`项目管理-企业标签-详情` | 函数：`labelSaveEntItem` | API文件：`src/api/jincai/apiServer.js:1197` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /label/delEntItem` | 接口名：`项目管理-企业标签-删除` | 函数：`labelDelEntItem` | API文件：`src/api/jincai/apiServer.js:1205` | 来源组件：`src/api/jincai/apiServer.js`
- `GET /label/save` | 接口名：`新增标签` | 函数：`labelSave` | API文件：`src/api/jincai/fundPlat/apiServer.js:1829` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET /label/labelItemList` | 接口名：`查询标签详情` | 函数：`labelItemList` | API文件：`src/api/jincai/fundPlat/apiServer.js:1846` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /label/saveItem` | 接口名：`新增标签属性` | 函数：`labelSaveItem` | API文件：`src/api/jincai/fundPlat/apiServer.js:1854` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 公司看板
- 组件文件：`src/api/kanban.js`
- `POST /kanban/tuijinzhongProjList` | 接口名：`推进中项目分布` | 函数：`getTuijinzhongProjList` | API文件：`src/api/kanban.js:5` | 来源组件：`src/api/kanban.js`
- `POST /kanban/deptManageList` | 接口名：`部门运营情况` | 函数：`getDeptManageList` | API文件：`src/api/kanban.js:14` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getProjPhaseList` | API文件：`src/api/kanban.js:23` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projBusinessList` | 接口名：`项目行业分布` | 函数：`getProjBusinessList` | API文件：`src/api/kanban.js:32` | 来源组件：`src/api/kanban.js`
- `POST /kanban/fundOperateInfoList` | 接口名：`基金运营情况` | 函数：`getFundOperateInfoList` | API文件：`src/api/kanban.js:41` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projOperateInfo` | 接口名：`项目指标接口` | 函数：`getProjOperateInfo` | API文件：`src/api/kanban.js:49` | 来源组件：`src/api/kanban.js`
- `POST /kanban/fundOperateInfo` | 接口名：`基金指标接口` | 函数：`getFundOperateInfo` | API文件：`src/api/kanban.js:58` | 来源组件：`src/api/kanban.js`
- `POST /kanban/strategy` | 接口名：`战略项目接口` | 函数：`getStrategy` | API文件：`src/api/kanban.js:74` | 来源组件：`src/api/kanban.js`
- `POST /kanban/businessIndicators` | 接口名：`经营指标接口` | 函数：`getBusinessIndicators` | API文件：`src/api/kanban.js:83` | 来源组件：`src/api/kanban.js`

### 部门看板
- 组件文件：`src/api/kanban.js`
- `POST /deptKanban/userProList` | 接口名：`人员项目分布` | 函数：`getPersonnelProjectsList` | API文件：`src/api/kanban.js:66` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/businessIndicators` | 接口名：`经营指标接口` | 函数：`getDeptBusinessIndicators` | API文件：`src/api/kanban.js:259` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projOperateInfo` | 接口名：`在管项目指标接口` | 函数：`getDeptProjOperateInfo` | API文件：`src/api/kanban.js:267` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projBusinessList` | 接口名：`项目行业分布` | 函数：`getDeptProjBusinessList` | API文件：`src/api/kanban.js:275` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getDeptProjPhaseList` | API文件：`src/api/kanban.js:283` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projStsList` | 接口名：`项目进度分布` | 函数：`getDeptProjStsList` | API文件：`src/api/kanban.js:291` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/performanceTrendList` | 接口名：`业绩完成趋势` | 函数：`getPerformanceTrendList` | API文件：`src/api/kanban.js:299` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/getAuthOrgList` | 接口名：`获取登录用户授权部门` | 函数：`getAuthOrgList` | API文件：`src/api/kanban.js:307` | 来源组件：`src/api/kanban.js`

### 运营看板
- 组件文件：`src/api/kanban.js`
- `POST /operateKanban/projOperateInfo` | 接口名：`在管项目指标接口` | 函数：`getOperateProjOperateInfo` | API文件：`src/api/kanban.js:93` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projDeptDistribution` | 接口名：`在管项目部门分布` | 函数：`getProjDeptDistribution` | API文件：`src/api/kanban.js:117` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projValDistribution` | 接口名：`在管项目估值分布` | 函数：`getProjValDistribution` | API文件：`src/api/kanban.js:125` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projRegionDistribution` | 接口名：`已投项目地域分布` | 函数：`getProjRegionDistribution` | API文件：`src/api/kanban.js:133` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projRateDistribution` | 接口名：`项目评级分布` | 函数：`getProjRateDistribution` | API文件：`src/api/kanban.js:141` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/investHisDataList` | 接口名：`历年投资分析` | 函数：`getInvestHisDataList` | API文件：`src/api/kanban.js:149` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/newProjHisDataList` | 接口名：`历年新增上市分析` | 函数：`getNewProjHisDataList` | API文件：`src/api/kanban.js:157` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/quitHisDataList` | 接口名：`历年退出分析` | 函数：`getQuitHisDataList` | API文件：`src/api/kanban.js:165` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/zgProjValueDataList` | 接口名：`在管项目市值分析` | 函数：`getZgProjValueDataList` | API文件：`src/api/kanban.js:173` | 来源组件：`src/api/kanban.js`

### 基金看板
- 组件文件：`src/api/kanban.js`, `src/api/report.js`
- `POST /fundKanban/scaleTargetData` | 接口名：`基金规模指标接口` | 函数：`getScaleTargetData` | API文件：`src/api/kanban.js:182` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundPhaseDistribution` | 接口名：`基金阶段分布` | 函数：`getFundPhaseDistribution` | API文件：`src/api/kanban.js:190` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundValue` | 接口名：`基金估值` | 函数：`getFundValue` | API文件：`src/api/kanban.js:198` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundEvaluateList` | 接口名：`基金评价构成` | 函数：`getFundEvaluateList` | API文件：`src/api/kanban.js:207` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundInveBalanceList` | 接口名：`基金剩余可投余额表` | 函数：`getFundInveBalanceList` | API文件：`src/api/kanban.js:215` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/projQuitDataList` | 接口名：`项目退出执行` | 函数：`getProjQuitDataList` | API文件：`src/api/kanban.js:230` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundExpireWarning` | 接口名：`基金到期预警` | 函数：`getFundExpireWarning` | API文件：`src/api/kanban.js:238` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundExpireWarningExport` | 接口名：`基金到期预警导出接口` | 函数：`fundExpireWarningExport` | API文件：`src/api/kanban.js:246` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundLastAmountList` | 接口名：`基金待分配金额` | 函数：`getFundLastAmountList` | API文件：`src/api/report.js:439` | 来源组件：`src/api/report.js`
- `POST /fundKanban/fundLastAmountListExport` | 接口名：`基金待分配金额导出` | 函数：`fundLastAmountListExport` | API文件：`src/api/report.js:448` | 来源组件：`src/api/report.js`

### 项目报
- 组件文件：`src/api/kanban.js`, `src/api/report.js`
- `POST /proj/inProgressReportForms` | 接口名：`推进中项目报表` | 函数：`inProgressReportForms` | API文件：`src/api/kanban.js:222` | 来源组件：`src/api/kanban.js`、`src/api/report.js`
- `POST /proj/inProgressReportFormsExport` | 接口名：`推进中项目报表导出` | 函数：`inProgressReportFormsExport` | API文件：`src/api/report.js:13` | 来源组件：`src/api/report.js`
- `POST /proj/inManagementReportForms` | 接口名：`在管项目报表` | 函数：`inManagementReportForms` | API文件：`src/api/report.js:57` | 来源组件：`src/api/report.js`
- `POST /proj/inManagementReportFormsExport` | 接口名：`在管项目报表导出` | 函数：`inManagementReportFormsExport` | API文件：`src/api/report.js:64` | 来源组件：`src/api/report.js`
- `POST /proj/quitReportForms` | 接口名：`退出项目报表` | 函数：`quitReportForms` | API文件：`src/api/report.js:83` | 来源组件：`src/api/report.js`
- `POST /proj/quitReportFormsExport` | 接口名：`退出项目报表导出` | 函数：`quitReportFormsExport` | API文件：`src/api/report.js:91` | 来源组件：`src/api/report.js`

### 功能权限菜单
- 组件文件：`src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET /menuPermissions/menuPermissionsDetailList` | 接口名：`获取详情页面菜单列表` | 函数：`menuPermissionsDetailList` | API文件：`src/api/mujijin/index.js:4` | 来源组件：`src/api/mujijin/index.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`

### 计划管理
- 组件文件：`src/api/mujijin/index.js`
- `POST /plan/list` | 接口名：`计划管理列表` | 函数：`planlist` | API文件：`src/api/mujijin/index.js:42` | 来源组件：`src/api/mujijin/index.js`

### 基金相关报表
- 组件文件：`src/api/report.js`
- `POST /fund/basicReportForms` | 接口名：`基金基本情况报表` | 函数：`basicReportForms` | API文件：`src/api/report.js:109` | 来源组件：`src/api/report.js`
- `POST /fund/basicReportFormsExport` | 接口名：`基金基本情况报表导出` | 函数：`basicReportFormsExport` | API文件：`src/api/report.js:117` | 来源组件：`src/api/report.js`
- `POST /fund/investProjReportForms` | 接口名：`基金投资项目情况报表` | 函数：`investProjReportForms` | API文件：`src/api/report.js:143` | 来源组件：`src/api/report.js`
- `POST /fund/investProjReportFormsExport` | 接口名：`基金投资项目情况报表导出` | 函数：`investProjReportFormsExport` | API文件：`src/api/report.js:159` | 来源组件：`src/api/report.js`
- `POST /fund/investorPayStatisticsReportForms` | 接口名：`基金投资人缴款统计报表` | 函数：`investorPayStatisticsReportForms` | API文件：`src/api/report.js:177` | 来源组件：`src/api/report.js`
- `POST /fund/investorPayStatisticsReportFormsExport` | 接口名：`基金投资人缴款统计报表导出` | 函数：`investorPayStatisticsReportFormsExport` | API文件：`src/api/report.js:184` | 来源组件：`src/api/report.js`
- `POST /fund/investEarningsStatisticsReportForms` | 接口名：`基金投资收益统计报表` | 函数：`investEarningsStatisticsReportForms` | API文件：`src/api/report.js:209` | 来源组件：`src/api/report.js`
- `POST /fund/investEarningsStatisticsReportFormsExport` | 接口名：`基金投资收益统计报表导出` | 函数：`investEarningsStatisticsReportFormsExport` | API文件：`src/api/report.js:216` | 来源组件：`src/api/report.js`
- `POST /fund/fundNameList` | 接口名：`基金名称下拉列表` | 函数：`getFundNameList` | API文件：`src/api/report.js:430` | 来源组件：`src/api/report.js`

### 投资人相关报表
- 组件文件：`src/api/report.js`
- `POST /investor/investFundStatisticsReportForms` | 接口名：`投资人已投基金统计报表` | 函数：`investFundStatisticsReportForms` | API文件：`src/api/report.js:234` | 来源组件：`src/api/report.js`
- `POST /fund/investFundStatisticsReportFormsExport` | 接口名：`投资人已投基金统计报表导出` | 函数：`investFundStatisticsReportFormsExport` | API文件：`src/api/report.js:241` | 来源组件：`src/api/report.js`
- `POST /investor/investProjStatisticsReportForms` | 接口名：`投资人投资项目统计报表` | 函数：`investProjStatisticsReportForms` | API文件：`src/api/report.js:259` | 来源组件：`src/api/report.js`
- `POST /investor/investProjStatisticsReportFormsExport` | 接口名：`投资人投资项目统计报表导出` | 函数：`investProjStatisticsReportFormsExport` | API文件：`src/api/report.js:266` | 来源组件：`src/api/report.js`
- `POST /custodian/fundStatisticsReportForms` | 接口名：`管理人公司管辖基金统计报表` | 函数：`fundStatisticsReportForms` | API文件：`src/api/report.js:284` | 来源组件：`src/api/report.js`
- `POST /custodian/fundStatisticsReportFormsExport` | 接口名：`管理人公司管辖基金统计报表导出` | 函数：`fundStatisticsReportFormsExport` | API文件：`src/api/report.js:300` | 来源组件：`src/api/report.js`

### 部门统计相关报表
- 组件文件：`src/api/report.js`
- `POST /department/performanceStatisticsReportForms` | 接口名：`部门投资业绩明细统计报表` | 函数：`performanceStatisticsReportForms` | API文件：`src/api/report.js:325` | 来源组件：`src/api/report.js`
- `POST /department/performanceStatisticsReportFormsExport` | 接口名：`部门投资业绩明细统计报表导出` | 函数：`performanceStatisticsReportFormsExport` | API文件：`src/api/report.js:332` | 来源组件：`src/api/report.js`
- `POST /department/investProjReportForms` | 接口名：`部门退出及浮盈明细统计报表` | 函数：`getInvestProjReportForms` | API文件：`src/api/report.js:357` | 来源组件：`src/api/report.js`
- `POST /department/investProjReportFormsExport` | 接口名：`部门退出及浮盈明细统计报表导出` | 函数：`getInvestProjReportFormsExport` | API文件：`src/api/report.js:364` | 来源组件：`src/api/report.js`

### 尽职调查报告
- 组件文件：`src/api/zijijin/index.js`
- `POST /duediligencerpt/list` | 接口名：`尽职调查报告列表` | 函数：`duediligencerptList` | API文件：`src/api/zijijin/index.js:114` | 来源组件：`src/api/zijijin/index.js`
- `POST /duediligencerpt/add` | 接口名：`新增尽职调查报告` | 函数：`duediligencerptSave` | API文件：`src/api/zijijin/index.js:355` | 来源组件：`src/api/zijijin/index.js`
- `GET /duediligencerpt/detail/{param}` | 接口名：`获取尽职调查报告详情` | 函数：`duediligencerptDetail` | API文件：`src/api/zijijin/index.js:364` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /duediligencerpt/delete/{param}` | 接口名：`删除尽职调查报告` | 函数：`duediligencerptDelete` | API文件：`src/api/zijijin/index.js:372` | 来源组件：`src/api/zijijin/index.js`

### 股权变动台账
- 组件文件：`src/api/zijijin/index.js`
- `POST /changeLedger/list` | 接口名：`股权变动台账列表` | 函数：`changeLedgerlist` | API文件：`src/api/zijijin/index.js:291` | 来源组件：`src/api/zijijin/index.js`

### 项目退出申请
- 组件文件：`src/api/zijijin/index.js`
- `POST /quitApply/list` | 接口名：`项目退出申请列表` | 函数：`quitApplyList` | API文件：`src/api/zijijin/index.js:627` | 来源组件：`src/api/zijijin/index.js`
- `POST /quitApply/add` | 接口名：`新增项目退出申请` | 函数：`quitApplySave` | API文件：`src/api/zijijin/index.js:636` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /quitApply/delete/{param}` | 接口名：`删除项目退出申请` | 函数：`quitApplyDelete` | API文件：`src/api/zijijin/index.js:645` | 来源组件：`src/api/zijijin/index.js`
- `GET /quitApply/detail/{param}` | 接口名：`获取项目退出申请详情` | 函数：`quitApplyDetail` | API文件：`src/api/zijijin/index.js:653` | 来源组件：`src/api/zijijin/index.js`
