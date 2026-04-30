# 基金管理（新增基金接口清单）

## 说明
- 按固定链路追踪：router/FundManage -> entryPage.vue -> holdFund(index.vue) -> AddDialog -> FormPage。
- 新增基金场景默认额外下钻 AddDialog 直接引用的本地表单组件一层。

## 入口文件
- `src/router/index.js`
- `src/views/fundPlat/mujijin/entryPage.vue`
- `src/views/fundPlat/mujijin/index.vue`
- `src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`

## 模块接口

### 新增基金
- 组件文件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`, `src/views/fundPlat/mujijin/component/addFund/FormPage.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/common.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/FormPage.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/FormPage.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/FormPage.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金管理人
- 组件文件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`, `src/views/fundPlat/mujijin/component/addFund/FormPage.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/McInfo.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`
- `POST /fundMcInfo/add` | 接口名：`基金管理人新增` | 函数：`fundMcInfoAdd` | API文件：`src/api/ei-web/McInfo.js:4` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMc/check` | 接口名：`检查管理人人是否存在` | 函数：`fundMcCheck` | API文件：`src/api/ei-web/McInfo.js:11` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfo/update` | 接口名：`基金管理人编辑` | 函数：`fundMcInfoUpdate` | API文件：`src/api/ei-web/McInfo.js:43` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /fundMcInfo/detail` | 接口名：`基金管理人详情` | 函数：`fundMcInfoDetail` | API文件：`src/api/ei-web/McInfo.js:52` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /manageTeam/list` | 接口名：`列表` | 函数：`manageList` | API文件：`src/api/ei-web/fundDetail.js:368` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /manageTeam/add` | 接口名：`新增` | 函数：`manageAdd` | API文件：`src/api/ei-web/fundDetail.js:376` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /manageTeam/detail/{param}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/{param}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`
