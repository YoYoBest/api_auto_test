# 项目管理（ProjectManage 接口清单）

## 说明
- 入口页来自 routerMap 里的 ProjectManage -> projPart/projList/tab。
- 一级模块归到项目管理；二级模块使用 el-tab-pane 的 label。
- 默认只统计 tab 对应页面组件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入，不递归其子组件。

## 入口文件
- `src/router/index.js`
- `src/views/projPart/projList/tab.vue`

## 模块接口

### 投前项目列表
- 组件文件：`src/views/projPart/projList/index.vue`, `src/views/projPart/projList/card/index.vue`, `src/views/projPart/projList/Modify.vue`, `src/api/ei-web/common.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/projPart/projList/index.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderList` | API文件：`src/api/ei-web/resourcePool.js:50` | 来源组件：`src/views/projPart/projList/index.vue`
- `DELETE /proj/delete/{param}` | 接口名：`删除项目信息` | 函数：`projDel` | API文件：`src/api/project/index.js:110` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `PUT /proj/updateProjStatus` | 接口名：`更新项目状态` | 函数：`updateProjStatus` | API文件：`src/api/project/index.js:239` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /projStop/save` | 接口名：`保存基金注销详细信息` | 函数：`saveStop` | API文件：`src/api/project/index.js:247` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /projStop/recover` | 接口名：`暂缓恢复` | 函数：`recoverStop` | API文件：`src/api/project/index.js:255` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /proj/addProj` | 接口名：`项目新增/更新/申请入库` | 函数：`projInfoSave` | API文件：`src/api/project/index.js:53` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /proj/detail/{param}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `POST /BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`selectGicsListInfo` | API文件：`src/api/zijijin/index.js:760` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commTNew/getCommTNewList` | 接口名：`查询战略性新兴产业` | 函数：`getCommTNewList` | API文件：`src/api/zijijin/index.js:768` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投后项目列表
- 组件文件：`src/views/projPart/projList/enterprise.vue`, `src/views/projPart/projList/card1/index.vue`, `src/views/projPart/projList/Modify.vue`, `src/api/ei-web/common.js`
- `POST /proj/afterList` | 接口名：`企业维度列表` | 函数：`projafterList` | API文件：`src/api/project/index.js:38` | 来源组件：`src/views/projPart/projList/enterprise.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderList` | API文件：`src/api/ei-web/resourcePool.js:50` | 来源组件：`src/views/projPart/projList/enterprise.vue`
- `POST /proj/addProj` | 接口名：`项目新增/更新/申请入库` | 函数：`projInfoSave` | API文件：`src/api/project/index.js:53` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /proj/detail/{param}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `POST /BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`selectGicsListInfo` | API文件：`src/api/zijijin/index.js:760` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commTNew/getCommTNewList` | 接口名：`查询战略性新兴产业` | 函数：`getCommTNewList` | API文件：`src/api/zijijin/index.js:768` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
