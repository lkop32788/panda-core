const panda = require("./panda_grpc_web_pb.js");
const extension = require("./extension_grpc_web_pb.js");

const grpcServerAddress = '/';
const extensionClient = new extension.ExtensionHostServicePromiseClient(grpcServerAddress, null, null);
const pandaClient = new panda.CorePromiseClient(grpcServerAddress, null, null);

module.exports = { extensionClient ,pandaClient};