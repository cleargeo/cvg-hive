const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("Hive", function () {
  it("should add a node", async function () {
    const Hive = await ethers.getContractFactory("Hive");
    const hive = await Hive.deploy();
    await hive.addNode(0x123, 1000);
    const node = await hive.nodes(0);
    expect(node.id).to.equal(0x123);
  });

  it("should record a transaction", async function () {
    const Hive = await ethers.getContractFactory("Hive");
    const hive = await Hive.deploy();
    await hive.addNode(0x123, 1000);
    await hive.addNode(0x456, 2000);
    await hive.proposeTransaction(0x123, 0x456, 500);
    const transaction = await hive.transactions(0);
    expect(transaction.sender).to.equal(0x123);
  });
});