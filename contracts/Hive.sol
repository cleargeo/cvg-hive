// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Hive {
    struct Node {
        address id;
        uint256 stake;
        bool isActive;
    }

    mapping(address => Node) public nodeMap;
    Transaction[] public transactions;
    uint256 public nodeCount;

    event NodeAdded(address indexed id, uint256 stake);
    event TransactionRecorded(address sender, address receiver, uint256 amount);

    constructor() {
        nodeCount = 0;
    }

    function addNode(address _id, uint256 _stake) public {
        require(!nodeMap[_id].id, "Node ID already exists");
        nodeMap[_id] = Node(_id, _stake, true);
        nodeCount++;
        emit NodeAdded(_id, _stake);
    }

    function proposeTransaction(address _sender, address _receiver, uint256 _amount) public {
        transactions.push(Transaction(_sender, _receiver, _amount, block.timestamp));
        emit TransactionRecorded(_sender, _receiver, _amount);
    }

    // Security: Only allow node owners to execute certain functions
    modifier onlyNode {
        require(nodeMap[msg.sender].id == msg.sender, "Not a node owner");
        _;
    }
}