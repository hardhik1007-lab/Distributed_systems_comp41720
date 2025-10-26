// init/rs-init.js
const config = {
  _id: "rs0",
  members: [
    { _id: 0, host: "mongo1:27017", priority: 2 },
    { _id: 1, host: "mongo2:27017", priority: 1 },
    { _id: 2, host: "mongo3:27017", priority: 1 }
  ]
};

print("Initiating replica set...");
rs.initiate(config);
print("Waiting for replica set to be ready...");
let status = null;
for (let i = 0; i < 30; i++) {
  try {
    status = rs.status();
    if (status.ok === 1 && status.members.some(m => m.stateStr === "PRIMARY")) {
      print("Replica set is ready.");
      break;
    }
  } catch (e) { }
  sleep(1000);
}
printjson(rs.status());