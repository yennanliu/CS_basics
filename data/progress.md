# Progress

# 2026-12-01

- TODO:
	- todo in progress.txt

	- needcode 150 review
		- https://neetcode.io/practice/practice/neetcode150

		- doing:
			- array & hash
				- 36 (todo)

			- 2 pointers
				- 42 (todo)

			- slide window
				- 239 (todo)

			- binary search
				- 4 (todo)

		    - linked list
		    	- 146 (todo)
		    	- 23 (todo)
		    	- 25 (todo)

		    - stack
		    	- 84 (todo)

		    - backtrack
		    	- 17 (todo)
		    	- 51 (todo)

		    - heap / PQ
		    	- 295 (todo)

		    - advanced graph (pass)
			- 1D DP (pass)
			- 2D DP (pass)

			- greedy
				- 45 (todo)
				- 134 (todo)

			- intervals
				- 1851 (todo)


		 - done:
		 	- trees
		 	- tries (pass)
		 	- graph





	- blind 75 review
		- https://github.com/yennanliu/CS_basics/issues/352

		- doing:
			- PQ
				- 295(todo)

			- advanced graphs
			- 1D DP (ing)
				- 91 (!!)
				- 322
				- 152
				- 139
				- 300

			- 2D DP (pass)

		- done:
			- array & hash
			- 2 pointers
			- slide window
			- linked list
			- stack
			- Tries (pass)
			- backtrack
			- graphs
			- greedy (ing)
				- 55 (todo)
			- intervals
			- bit op
			- binary search
			- math & geometry
			- Trees




- Cheatsheet review
	
	- Doing


		- 複雜度速查表 — 經典演算法與資料結構
			- https://yennj12.js.org/CS_basics/cheatsheets/complexity_cheatsheet.zh.html



		- Matrix — 實戰題解
		- 時間與空間複雜度 — 經典 LC 程式碼逐題解析


		- Queue 佇列
		- 樹的序列化與字串編解碼
		- 字典樹（Trie）
		- 樹的模式模板 — 索引與走訪變形
		- 樹的建構
		- 排序演算法與技巧




	- Done
		- Hash Map Cheatsheet（雜湊表速查）
		- 雙指標
		- 陣列
		- 差分陣列
		- 二分搜尋
		- 滑動視窗
		- 堆疊（Stack）
		- Linked List（鏈結串列）
		- 二元樹
		- BFS（廣度優先搜尋）
		- DFS（深度優先搜尋）
		- 堆積與優先佇列
		- 字串演算法與操作
		- 樹的 LCA、距離與路徑問題
		- 圖論演算法
		- 樹狀資料結構 — 概念與模式
		- 動態規劃（DP）
		- BST (Binary Search Tree)（二元搜尋樹）
		- Prefix Sum (前綴和)
		- 0/1 背包 DP（0/1 Knapsack 中文詳解）
		- 掃描線（Line Sweep）演算法
		- Matrix Data Structure
		- Python 技巧與慣用寫法
		- 回溯（Backtracking）
		- 背包 DP（0/1、完全背包、Coin Change）
		- Stack — 運算式解析
		- 對答案做二分搜尋
		- Palindrome (回文)
		- LeetCode 模式指南
		- Dijkstra’s Algorithm
		- Union Find（併查集）
		- 拓撲排序 - 完整指南
		- 單調堆疊資料結構




- Sys design
	- DE sys design blog:
		- https://yennj12.js.org/yennj12_blog_V4/posts/de-system-design-interview-part7-adtech-click-billing-attribution-zh/



	- 資深資料工程師 SQL 面試題 (ing)
		- https://yennj12.js.org/CS_basics/faqs/de_sql_interview_questions.zh.html



- TO practice

	- Hash map

		- 模板 4 —— 一樣是對前綴和掃一趟，只是鍵換成起點的值，值換成最小前綴。
			- 3026

		- 模板 9：虛擬映射（重新映射)
			- LC 710 (hard)

	- matrix
		- https://yennj12.js.org/CS_basics/cheatsheets/matrix.zh.html
			- 主對角線（Primary / Main Diagonal）
			- 副對角線（Secondary / Anti-Diagonal）


	- 2 pointers

		- 模板 4：子序列比對，一個指標永遠前進 — LC 392 

		- 模板 5：合併兩個有序陣列，從後面往前填 — LC 88

		- 可刪字元的回文
			- 	LC 680, LC 1216 — palindrome.md

	- Array

		-  Lazy iterator
			- 251
			— LC 341

		- Template 4: Frequency Array + Running Count (!!!)
			- 2657

		- 1-2-3) 索引貢獻計數（統計每個元素在所有子陣列中出現幾次）
			- 2063

		- Template 9: Cyclic Sort, Index as Hash 
			— LC 41

		- Template 11: Running State Scan, Last-Seen Index 
			— LC 849



	- 差分陣列
		

		- 模式 8：前綴最大值
			- https://yennj12.js.org/CS_basics/cheatsheets/prefix_sum.zh.html#%E6%A8%A1%E5%BC%8F-8%E5%89%8D%E7%B6%B4%E6%9C%80%E5%A4%A7%E5%80%BC

			- 769
			- 768
			- 978
			- 2012

		- 模式 9：前綴 + 後綴拆分
			- https://yennj12.js.org/CS_basics/cheatsheets/prefix_sum.zh.html#%E6%A8%A1%E5%BC%8F-9%E5%89%8D%E7%B6%B4--%E5%BE%8C%E7%B6%B4%E6%8B%86%E5%88%86

			- 2017
			- 724
			- 238
			- 2906


		- 模板 5：搭配座標壓縮的最佳化版

		- 模板 6：覆蓋圖 + 貪婪填補
			- LC 3964

		- 模板 7：區間指派 + 區間 Max（線段樹搭配懶標記傳遞)
			- 699

		- easy
			LC 598: Range Addition II - 找出最小受影響區域
			LC 1854: Maximum Population Year - 簡單時間軸
			LC 1893: Check if All Integers in Range Are Covered - 區間覆蓋

		- Medium（核心）


			LC 370: Range Addition - 經典差分陣列
			LC 1109: Corporate Flight Bookings - 航班座位分配
			LC 1094: Car Pooling - 資源容量驗證
			LC 253: Meeting Rooms II - 最少需要幾間會議室
			LC 729: My Calendar I - 不能重複預訂
			LC 731: My Calendar II - 允許重複預訂一次
			LC 2021: Street Light Brightness - 區間照明
			LC 2158: Amount of New Area Painted - 顏色區段
			LC 2536: Increment Submatrices by One - 二維更新
			LC 2772: Apply Operations to Array - 全部歸零


	- 二分搜尋

		- 模板 2：Lower 與 Upper Bound
			- LC 34
			- LC 35
			- 852, 162

		- 相似題目：在每個 key 的索引清單裡計數或跳躍
			- 981

		- 模板 7：順著斜率找峰值 
			— LC 162 

		- LC 275 H-Index II
		- LC 1268


	- slide window

		- 計算符合條件的子陣列／子字串個數
			- 713 !!! (sub valid arr cnt = `j-i+1`)
			- 992

		- 模板 6：用「至多」相減湊出「恰好 K」
			— LC 992 (!!!)

		- 模板 6：用「至多」相減湊出「恰好 K」
			- 2062
			- 930
			- 904

		- 模板 7：遺傳性限制 — 只檢查新進元素 
			— LC 4067 


	- Stack

		- 括號／巢狀驗證
			- 921, 1541

		- 括號修復／計量
			-  1249, 856

		- 堆疊上的 O(1) 彙總值
			- 155

		- 作用域／上下文帳本
			- 巢狀上下文（縮排、start/end 事件）
			- 388 (!!!)
			- 636 (todo!!!)
			- 591

		- 放 (char, count) 配對的堆疊
			- 1544
			- 394

		- 模板 2：括號配對 —— LC 20
			- 1249
			- 921


		- 模板 3：單調堆疊 —— Next Greater／Smaller (!!!)
			- — LC 739 ⭐ · LC 496 · LC 503 （環狀：走 2n） · LC 901 （線上 span） · LC 907 （貢獻計數） · LC 84 （兩側的 next smaller）

	- Linked list

		- Template 2: Dummy Head Deletion
		 	— LC 203

		- Template 2: DummyTemplate 3: Two Dummies, Split then Join 
			— LC 86 (!!)

	- binary tree

		- LC 652 - Find Duplicate Subtrees

		- LC 958（Check Completeness of a Binary Tree） (!!)

		- 0-4) 三種形狀共通的坑 — 是重置，不是停止
			- 298 (!!!)

			- 實作變形：一個節點兩條連續串 
				— LC 549 

		- Path Sum II，根到葉路徑 
			— LC 113

		- 模板 7：數完全樹的節點 
			— LC 222

		- 模板 8：O(1) 空間串接同層節點 
			— LC 117 
			- LC 116

		- 模板 10：後序的結構性修改 
			— LC 1110

			- LC 814（Binary Tree Pruning）








# 2026-11-06

- TODO:
	- `must_lc_list.md` -> ing
		- https://github.com/yennanliu/CS_basics/pull/207

	- final_week_review.md
			- https://github.com/yennanliu/CS_basics/pull/208

	- needcode 250 -> ing
		- https://neetcode.io/practice/practice/neetcode250
		- Array & hash - done
			- Subarray Sum Equals K - TODO
			- First Missing Positive - TODO
		- 2 pointers - done
			- Valid Palindrome II - todo
			- Merge Sorted Array - todo
		- slide window - done
			- Find K Closest Elements - todo
		- binary search - ing
			- Search Insert Position - todo
			-  Search in Rotated Sorted Array II - todo
			-  Split Array Largest Sum - todo
			- Find in Mountain Array - todo
		- linked list - pass
		- stack - done
		- trees - done
		- trie - done
		- backtrack - pass
		- PQ - ing
			- IPO - todo
		- graphs - done
		- advanced graphs - ing
			- Find Critical and Pseudo Critical Edges in Minimum Spanning Tree - todo
			- Build a Matrix With Conditions - todo
			- Greatest Common Divisor Traversal - todo
		- 1D DP - done
			- Stone Game III - todo
		- 2D DP - done
			- Longest Increasing Path In a Matrix - todo
			- Distinct Subsequences - todo
		- intervals - done
			- Minimum Interval to Include Each Query - todo









	- needcode 150 -> ing
		- https://neetcode.io/practice/practice/neetcode150
			- Array & hash - done
			- 2 pointers - ing
				- Trapping Rain Water (pass)
			- slide window - done
			- binary search - ing
				- Median of Two Sorted Arrays (pass)
			- linked list - pass
			- stack - ing
				- Largest Rectangle In Histogram (pass)
			- tree - done
			- trie - done
			- backtrack - (pass)
			- heap / PQ - done
			- graphs - done
			- advanced graphs (ing)
				- Reconstruct Itinerary (pass)

			- 1D dp - done
			- 2D dp - ing
				- Longest Increasing Path in Matrix (pass)
				- Distinct Subsequences (pass)
				- Burst Balloons (pass)
				- Regular Expression Matching (pass)

			- greedy - pass
			- intervals - ing
				 -  Minimum Interval to Include Each Query (pass)
			- bit OP - pass
			- math - pass




	- blind 75 -> done
		- https://neetcode.io/practice/practice/blind75
		 	- linked list - pass
		 	- Trees - done
		 	- Tries - pass
		 	- backtrack - done
		 		- Combination Sum - (pass)
		 	- greedy  - (pass)
		 	- big op - (pass)
		 	- math - (pass)

		 	










	- LC Top 100 like -> done
		- https://leetcode.com/studyplan/top-100-liked/


	- classics_lc_hard.txt
		- review chearsheet:
			- https://github.com/yennanliu/CS_basics/pull/140
				- dp_bitmask.md






	- LC weekly
		- `data/lc_weekly/lc_weekly_gpt.md`
			- Weekly Contest 524 (ing)
				- https://leetcode.com/contest/weekly-contest-524
		
		- LC docs contest
			- https://leetcode.doocs.org/contest/



		- `scan` (ONLY idea, no implement)
			- 第 258 场周赛(2021-09-12 10:30, 90 分钟) 参赛人数 4519
			
			- weekly 270 (ing)
				- https://leetcode.com/contest/weekly-contest-270

						- 2048 (ing) -> note, again!!


- ★★★★★



- 複雜度分析練習題
	- https://yennj12.js.org/CS_basics/cheatsheets/complexity_drills.zh.html
		`練習 17：在迴圈中串接字串`




- Complexity Quiz
	- https://yennj12.js.org/CS_basics/lc-complexity-quiz.html






- python_trick.md
	- https://yennj12.js.org/CS_basics/cheatsheets/python_trick.zh.html
		- `相關 LeetCode 題目：`








- Design — 實戰題解
	- https://yennj12.js.org/CS_basics/cheatsheets/design_examples.zh.html
		- `模板 B - 掃描線差分計數（最大重疊）`


		

- 動態規劃（DP） (review)
	- https://yennj12.js.org/CS_basics/cheatsheets/dp.zh.html


- DP 模式總表 (review)
	- https://yennj12.js.org/CS_basics/cheatsheets/dp_pattern.zh.html
		- 13. 加權區間排程 DP（排序 + 二分搜尋）
			- again: LIS - binary search approach


- DP 迴圈順序與相依性
	- https://yennj12.js.org/CS_basics/cheatsheets/dp_loop_order.zh.html






- 位元遮罩 DP（狀態壓縮）
	- https://yennj12.js.org/CS_basics/cheatsheets/dp_bitmask.zh.html



- Bit Manipulation — 實戰題解
	- https://yennj12.js.org/CS_basics/cheatsheets/bit_manipulation_examples.zh.html
		- `3) Single Number III — LC 260 —— 用最低的相異位元切開`


- Segment Trees ??
	- do when still have time



- time_space_complexity.md


- review `all recent updated cheatsheets`
	- git commit msg



- OK:
	- Array.md (2)
	- Hash Map Cheatsheet（雜湊表速查) (2)
		- again
			- 題目 → 模式決策表
	- 雙指標 (2) 
	- 滑動視窗 (2)
	- Binary Search
	- 二元樹
	- BFS（廣度優先搜尋)
	- DFS（深度優先搜尋)
	- 動態規劃（DP)
	- 字串演算法與操作
	- 堆疊（Stack）
	- 圖論演算法
	- BST (Binary Search Tree)（二元搜尋樹)
  - 堆積與優先佇列
  - 二分搜尋
  - 樹的 LCA、距離與路徑問題
  - Linked List（鏈結串列）
	- 樹狀資料結構 — 概念與模式
		- https://yennj12.js.org/CS_basics/cheatsheets/tree.zh.html
		- tree2.zh.html
			- `高度 vs 深度模式`
				- again
	- 對答案做二分搜尋
	- 樹的序列化與字串編解碼
		- https://yennj12.js.org/CS_basics/cheatsheets/tree_codec.zh.html
			- again:
				- https://yennj12.js.org/CS_basics/cheatsheets/tree_codec.zh.html#%E7%94%A8%E5%89%8D%E5%BA%8F%E8%B5%B0%E8%A8%AA%E5%BA%8F%E5%88%97%E5%8C%96%E4%BA%8C%E5%85%83%E6%A8%B9

	- 0/1 背包 DP（0/1 Knapsack 中文詳解）
	- Set — 實戰題解
	- 回溯（Backtracking)
	- 字串演算法 — 實作範例
	- 陣列 — 題目實作
	- 前綴和 — 範例詳解
	- 雙指標 — 實例解析
	- Matrix Data Structure
	- 背包 DP（0/1、完全背包、Coin Change)
	- 雜湊表 — 題目詳解
	- Trie — 實戰題解
	- Matrix — 實戰題解
	- Stack — 實戰題解
	- LeetCode Patterns Guide
	- BFS —— LeetCode 解題實作
	- DFS — 實戰題解
	- Dijkstra — 實戰題解
	- 圖論 — 實戰題解
	- 拓撲排序 — 實戰題解
	- 樹 — LeetCode 實戰題解
				- again
					- 2. 取得深度（前序 DFS）
					- 4. 和節點間距離的關係
					- 節點間距離 = 搭配 LCA，用 getDepth() 算兩次

	- 掃描線 — 實戰題解
	- DP — 實戰題解
	- 併查集（Union Find） — 實戰題解
	- DP 模式總表
	- 數位 DP（在限制下數數字）
	- 堆積（Heap） — 實戰題解
	- 回溯 — 實戰題解
	- 二分搜尋 — 實戰題解
	- 字串 DP（雙序列網格模式） (!!!)
			- again
				- 合法括號字串模式（LC 678)
	- 進階堆積技巧 (!!!)
	- 時間與空間複雜度 — 經典 LC 程式碼逐題解析 (!!!)
			- Again
				- 7) 樹 — 時間看節點數，空間看樹高（最經典的坑） 
	- 複雜度速查表 — 經典演算法與資料結構
	- Linked List（鏈結串列）





- Others
	- recent updated cheatsheet
	- TODO LC:

		- LC discussions - G
			- https://github.com/yennanliu/CS_basics/pull/200


		- Scan line
			- 253
			- 2406 (!!!) (PQ, scan line)
			- 2021 (!!!)
			- 1353
			- 621
			- 986 (scan line !!)

		- backtrack
			- 22
			- 93
			- 140




		- Topo sort
			- 210 
			- Alien Dictionary — LC 269  (!!!)
			- Sequence Reconstruction — LC 444
			- Parallel Courses — LC 1136



		- Graph
			- Minimum Height Trees
				- 310 (!!!)


			- Open the Lock
				- 752 (!!!)

			- Course Schedule IV
				- 1462 (!!!)

			- Account merge
				- 721 (!!!)


			- Bus Routes 
				— LC 815

			- Course Schedule (series)
				— LC 207
				- 210
				- 1462
				- 630

			- Longest Increasing Path in a Matrix 
				— LC 329

			- Most Stones Removed with Same Row or Column
				— LC 947

			- 計算連通分量數 + 多餘的邊
				- LC 1319

			- Possible Bipartition 
				— LC 886

			- 二分圖判定（2-著色)
				— LC 785 (!!!!)





		- Union find
			- Number of Provinces
				- 547

			- Graph Valid Tree 
				— LC 261

			- 用剩餘量累計
				- Count Unreachable Pairs of Nodes — LC 2316

			- 排序邊（Kruskal 風格）
				- LC 1631

			- 在 email 上做併查集
				- 721

			- 併查集 + 排序
				- LC 1202

			- 把同列或同欄的石頭 union 起來；答案 = 石頭數 − 元件數
				— LC 947 (UF, dfs)






		- DFS
			- 取得樹中每個節點的 累加總和
				- 663
				- 508

			- Serialize and Deserialize Binary Tree
				- 297

			- Serialize and Deserialize BST
				- 449

			- Delete Node in a BST
				— LC 450 (!!!)

			- Delete Node in tree
				- 1325

			- Find Duplicate Subtrees
				— LC 652
				- 694
				- 572
				- 508

			- Trim a BST
				 — LC 669

			- Maximum Width of Binary Tree 
				— LC 662

			- Split BST 
				— LC 776

			- Most Frequent Subtree Sum 
				— LC 508

			- Max Area of Island 
				— LC 695

			- Binary Tree Paths 
				— LC 257

			- Path Sum II
				- 113
				- 112

			- Sum Root to Leaf Numbers 
				— LC 129
				- 988

			- Clone Graph
				— LC 133

			- Sentence Similarity II 
				— LC 737 (!!!)
				- 734

			- Minesweeper 
				— LC 529

			- K-th Largest Perfect Subtree Size in Binary Tree 
				— LC 3319 (!!)

			-  Satisfiability of Equality Equations 
				— LC 990

			- Print Binary Tree 
				— LC 655

			- Evaluate Division 
				— LC 399

			- 2 pass DFS
				- LC 130. Surrounded Regions

			- Evaluate Division
				— LC 399

			- 修改與多狀態範例
				- LC 1110
				- 1325
				- 669
				- 1676

			- Flatten Binary Tree to Linked List 
				— LC 114 (!!!)
				- 426
				- 897

			- (由下而上的多狀態貪婪）
				- Binary Tree Cameras — LC 968
				- 337
				- 979
				- 1373





		- BFS
			- 在狀態空間上做 BFS
				- Open the Lock - LC 752

				- 同樣的狀態空間 BFS，只是把盤面壓平成字串
					- Sliding Puzzle（LC 773)
					- 433

			- 多源 BFS
				- Walls and Gates（LC 286)
				- 542

			- 在抽象圖上做 BFS（數字分解）
				- Perfect Squares（LC 279)

			- 樹 → 圖 + BFS 
				- Closest Leaf in a Binary Tree（LC 742）
				- 863
				- 1192
				- 2385
				- 742
				- 1740
				- 1530

			- 用層序 BFS 接好 next 指標
				- 116
				- 117
				- 102

			-  層序 BFS 停在 depth - 1 再重接指標
				- Add One Row to Tree 
					- LC 623
				- 617
				- 971





		- Trie
			- 前綴比對：找出有共同前綴的字
				- 14
			- XOR Trie：解 XOR 問題的二進位字典樹
				- 421
				- 1707

		- Topo sort
			- 拓撲排序：把 DAG 的節點排序
				- 207
				- 209
			- BFS 剝葉子
				-  Minimum Height Trees（LC 310）


		- 數學與數論 — LC 204
				- 快速冪：高效計算次方
					- 50
					- 372


		- Greedy
			- 活動選擇：選出最多互不重疊的活動
				- 646

		- 樹狀陣列（BIT）／線段樹 — LC 307
			 - 區間和查詢：高效的前綴和
			 	- 307, 308
			 - 逆序對計數：數陣列裡的逆序對
			 	- 315
			 - 座標壓縮：處理超大的座標範圍
			 	- 218

	  - Union find

	  	- 路徑壓縮：最佳化 find 操作
	  		- 721

	  	- 按秩合併：平衡樹高
	  		- 1101



		- 0/1 knapsack
			- 二維容量
				- LC 474 Ones and Zeroes
			- LC 1049 - Last Stone Weight II (!!!)
				- 494
				- 416
			- 深入：分組 0/1 背包 (分組背包)
				— LC 4040

		- Matrix

			- Matrix Block Sum — 二維前綴和
				— LC 1314
				- 304
				- 308
				- 1292


			- 在兩條對角線上找最大質數
				- 2614
			- 模式 1：矩陣走訪題
				- https://yennj12.js.org/CS_basics/cheatsheets/matrix.zh.html#%E6%A8%A1%E5%BC%8F-1%E7%9F%A9%E9%99%A3%E8%B5%B0%E8%A8%AA%E9%A1%8C

			- 模式 1b：對角線分組題（key = i - j）
				- https://yennj12.js.org/CS_basics/cheatsheets/matrix.zh.html#%E6%A8%A1%E5%BC%8F-1b%E5%B0%8D%E8%A7%92%E7%B7%9A%E5%88%86%E7%B5%84%E9%A1%8Ckey--i---j

			- 模式 5 的模板：矩陣乘法與運算
			 	- https://yennj12.js.org/CS_basics/cheatsheets/matrix.zh.html#%E6%A8%A1%E5%BC%8F-5-%E7%9A%84%E6%A8%A1%E6%9D%BF%E7%9F%A9%E9%99%A3%E4%B9%98%E6%B3%95%E8%88%87%E9%81%8B%E7%AE%97

			 - Diagonal Traverse   — (r+c) % 2 奇偶性
			 		— LC 498
			 		- 1424
			 		- 54
			 		- 59

			 - 依 i - j 把格子分組（同一條對角線），各組排序後，再照 row-major 順序寫回矩陣。
			 	- 1329

			 - Image Smoother  — 8 方向鄰域
			 	— LC 661

			 - 對答案二分搜尋
			 	- LC 378

			 - 在 DAG 上做記憶化 DFS
			 	- LC 329




		- 2 pointers
			- 原地改寫（快慢指標）
				- 26
				- 80
			- Next Permutation
				- 31
				- 556
				- 1053
			- DI String Match 
				— LC 942

			- 3Sum Closest
				— LC 16

			- Insert Interval 
				— LC 57



		- array
			- 1567

			- 1) First Missing Positive
				— LC 41  (hard)


			- Product of Array Except Self
				— LC 238 


			- 5) Best Time to Buy and Sell Stock —
				- LC 121
				- LC 122


		- String

			- 模式：枚舉切點 + 產生合法的數字格式
				- 816

		- prefix sum

			- prefix cnt !!!!
				- 1124
				- 525
				- 1248
				- 325
				- 1590
				- 523
				- 1371
				- 1542
				- 560
				- 1171
				- 2488
				- 930
				- 974

			- prefix - suffix !!!
				- 238
				- 2483
				- 2256
				- 2016
				- 42
	
	
			- 前綴最大值／後綴最小值的掃描
				- 2012
				- 768
				- 769
				- 42

			- 固定視窗與成對視窗
				- 1031
				- 123
				- 689
				- 560
				- 644

			- 二維前綴和
				- 1292
				- 304
				- 1314

			- 7) Range Addition II / 差分陣列上的前綴和 
				— LC 1094

			- Flip String to Monotone Increasing - prefix sum + dp
				- 926



		- HashMap
			- 1010

			- {digit: last index} 雜湊表 + 由左往右的貪婪掃描
				- 670

			- 滑動視窗 + HashMap（頻率計數）+ 追蹤 max_freq
				- 424

			- K-diff Pairs in an Array
				- 532

			- Sentence Similarity
				— LC 734

			- Brick Wall 
				— LC 554

			- Smallest Common Region 
				— LC 1257

			- 核心想法：配對乘積的頻率 → 組合計數
				- 1726
				- 1512
				- 447
				- 2266

			- Minimum Operations to Sort Binary Tree by Level
				- LC 2471
				- 1151
				- 2134
				- 765
				- 41

			- Palindrome Pairs
				- LC 336

			- 把奇數轉換掉 → 前綴和計數
				- 1248
				- LC 560 
			- at_most
				- https://yennj12.js.org/CS_basics/cheatsheets/hash_map_examples.zh.html#%E5%8F%A6%E4%B8%80%E7%A8%AE%E5%81%9A%E6%B3%95%E6%BB%91%E5%8B%95%E8%A6%96%E7%AA%97atmost-%E6%8A%80%E5%B7%A7

			- Count Primes 
				— LC 204


			- 滾動視窗雜湊：增量地更新雜湊值
				- 1316
				- 1554

			- 多鍵雜湊：把多個屬性組成一個 key
				- 356
				- 447



		- TreeMap 是 O(log n)
			- LC 729

		- Set:
			- 變化型 B：查的是轉換過的 key，不是元素本身
				— LC 532
			- 把集合當索引
				- 128
			- 變化型：同樣三組集合，但回溯時要加入／移除 
				— LC 36, 37
			-  Minimum Area Rectangle — 一個裝編碼過的點的集合
				- LC 939
			- Number of Distinct Islands 一個裝正規化形狀的集合
				- LC 694
			- Insert Delete GetRandom O(1) (good trick) !!!
				— LC 380
		
		- PQ:
			- 1481 (!!!)
			- 373 (!!!)
			- 767
			- 2034

			- lazy deletion
				- Most Frequent IDs — LC 3092
				- 2349
				- 2034
				- 1845
				- 2073

			- Divide Intervals Into Minimum Number of Groups 
				— LC 2406 (!!!)
				- 1353


			- 每一單位時間只能服務一個項目」 + 「每個項目有一段有效期 / 截止日」 
				- 依區間開始排序，堆積依區間結束排序。

				- Maximum Number of Events That Can Be Attended
					— LC 1353 (!!!)

				- 630
				- 502

			- 最大堆積 + 冷卻佇列（貪婪排程）
				- 767
				- 502
				- 1675

			- 任務排程：把任務執行順序最佳化
				- 358
				- 621 (!!!)

			- CPU 排程：行程排程演算法
				- 1834

			- Task Scheduler
				- 621

			- 模板 3：Shortest Subarray with Sum ≥ K
				- 862
			- 模板 4：滑動視窗中位數 — 有序多重集合／兩個堆積（LC 480）
				- 480

			- 合併區間：排序 + 堆積處理重疊區間
				- 1229

			- 合併 k 個陣列：合併 k 條串列的延伸
				- 632




		- DP:
			- 5

			- 合法括號字串模式 
				-（LC 678) !!!!

			- 最長遞增子序列（LIS)
				- 300

			- 最長共同子序列（LCS）

			- 二維網格題目
				- Maximal Square 
					— LC 221 
				- Minimum Path Sum
					- 64

			- 組合 (LC 518)
			- 排列 (LC 377)
				- compare with `0/1 Knapsack`
			
			- String:
				- Template 7：原地 char 陣列 — 先標記再重建 — LC 1249
					- 1249
				- Template 8：依最後出現位置貪婪切分 — LC 763
					- 763 !!!

			- Count Square Submatrices with All Ones 
				- (LC 1277)
				- 1504

			- Maximal Rectangle — 逐列降維成直方圖
				-  LC 85
				- 1504
				- 221

		  — 三狀態 DP
		  	- (LC 309)
		  	
		  	- other similar
		  		- 122
		  		- 714
		  		- 123
		  		- 188

		  - 線性 DP，檢查一位／兩位數
		  	- 91
		  	- 639
		  	- 1137

		  - 完全背包（最少個數）
		  	- 279

		  - 線性 DP（拆 vs 不拆）
		  	- 343 (!!!)

		  - 雙狀態 DP（同色／異色）
		  	- 276

		  - 萬用字元／正規表達式比對 DP
		  	- 44
		  	- 10

		  - 隱式 DAG 上的記憶化 DFS
		  	- 329

		  - 記憶化 vs 表格化：什麼時候用哪個
		  	- https://yennj12.js.org/CS_basics/cheatsheets/dp_pattern.zh.html#%E8%A8%98%E6%86%B6%E5%8C%96-vs-%E8%A1%A8%E6%A0%BC%E5%8C%96%E4%BB%80%E9%BA%BC%E6%99%82%E5%80%99%E7%94%A8%E5%93%AA%E5%80%8Bs




		- stack

			- 394 (!!!)

			- 模式：帶字元計數配對的堆疊 !!!
				- 1209
				- 32 (dp, stack, "(, )" cnt) 

			- 括號家族 —— 同一個模板的四種變形 / LC 20 模板的各種變化
				- 1249
				- 856

				- 921

			- 變化點：我們要的是最長合法區段的長度，所以堆疊存索引
				- 32

			- 變化點：堆疊的每一格存的是那個深度裡累積的分數
				- 856

			- 把括號模板當成歸約器用
				- 1963


			-  顯式堆疊迭代器	
				— LC 173, LC 341 

			- 模板 4：Min Stack —— O(1) getMin —— LC 155
				- 155
			- 模板 6：作用域／上下文帳本 —— LC 388, LC 636  !!!! (g !!!)
				- 388
				- 636

		- Mono stack
			- 503
			- 739

			- 滑動視窗最大值：以雙端佇列為主的模式
				- 239 (!!!)
				- 1438

			- 單調堆疊 —— 貪婪移除與字典序
				- 402
				- 316
				- 1081
				- 1673


			- 貢獻度計數：對每個元素問「它主宰了幾個子陣列？」 !!!
				- 907
				- 2104
				- 84

			- 串流版單調堆疊
				- 901

			- Car Fleet
				- LC 853

		- binary search
			- 1150

			- lower_bound 是主力
				-  LC 278、744、436、1150、528、300

			- 把權重變成連續區段，再二分搜尋
				- 528
				- 497

			- Find Right Interval 
				- (LC 436)  (!!!)
				- 35
				- 34

			- 2.4) 雙調 / 山脈陣列 — 遞減順序的翻轉
				- 1095	
				- 852		
				- 162
			
			- Split Array Largest Sum 
				— LC 41

			- work with graph
				- LC 778

			- 最小化最大值 (again!)
				- LC 2616
			- 最大化最小值 (again!)
				- 1552
			- Time Based Key-Value Store 
				- (LC 981)


		- Dijkstra
			- Dijkstra 演算法：用最小堆求最短路徑
				- 742

			- 743
			- Max PQ
				- 1514 (!!! not min PQ, use max PQ instead)

			- Swim in Rising Water — LC 778 — 網格上的極小化極大
				- 1631
				- 778

			- 隱式圖上的最佳優先搜尋 
				— LC 373

			- Kth Smallest Element in a Sorted Matrix
				- LC 378




		- Tree LCA

			 - LCA 變形 — 含所有最深節點的最小子樹
			 	- LC 865 / LC 1123 (again!!!)
			 	
			 - Move Parent 模式 - 雙向樹走訪
			 	- 863
			 - 兩節點之間的距離
			 	- 1740


	  - Tree
			 - 2 sum on tree
			 	- LC 437 Path Sum III
			 		- 用前綴和數路徑
			 	- LC 113 Path Sum II
			 	- LC 122 Path Sum

			 - Path
			 	-  LC 687 Longest Univalue Path
			 - 高度驗證模板
			 	- LC 110
			 - 最小深度 — 遞迴寫法與它的獨子陷阱
			 	- LC 111
			 - 全域最大值更新模板
			 	 — LC 124 
			 - 路徑累加模板
			 	- LC 112
			 - 路徑 + 回溯模板
			 	— LC 113 
			 - 3.4) 路徑計數模板
			 	 — LC 437
			 - 3.5) 路徑數值組建模板
			 	 — LC 129
			 - 3.7) 最長路徑模板
			 	 — LC 543
			 - 3.8) 同值路徑模板
			 		— LC 687
			 - 7.2) 樹攤平模板
			 	  — LC 114
			 - 7.3) 樹合併模板 
			 	  — LC 617
			 - O(1) 空間的層串接模板
			 	  — LC 117
			 	  - LC 116
			 - 後序樹 DP（回傳一對值）模板
			 	  — LC 337
			 
			 - 完全樹節點計數模板	
			  	— LC 222 

			 - 序列化／反序列化
			 		- LC 105, 106
			 		- 297
			 - 樹轉字串
			 	 - 606
			 - Subtree of Another Tree
			 	 - 572
			 	- string <--> tree
			 			- 606 (do !!!)
			 			- 536
			 			- 449
			 			- 652/572
			 			- 331
			 			- 1028


			 - Maximum Width of Binary Tree 
			 		— LC 662


			 - 計數問題有三種樣態 —— 一般樹、完美樹、完全樹（LC 222）—— 差別只在「結構讓你能跳過多少東西」。


			 - 變形 — Flip Equivalent Binary Trees
			 	 - (LC 951)

			 	- Balanced Binary Tree 
			 		— LC 110


			 	- Boundary of Binary Tree
			 		- LC 545


			 	- Minimum Depth of Binary Tree
			 		- LC 111

			 	- Binary Tree Maximum Path Sum 
			 		— LC 124



		Linked list
			- LRU, LFU
				- 146
				- 460
			- 反轉 K 個節點的輔助函式模式
				- 92
				- 25
				- 206


		- =================








		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- Difference array
			- 3964
		- Binary Search
			- 35
			- 34
			- find peak
				- 162
				- 852
			- Minimize the Maximum
				- 2616
			- recursive
				- 704
			- Binary Search on Answer Space
				- 410
		- stack
			- 1963
			- Delay-Insert to Stack (act on pre_op, not current op)
				- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#1-5-delay-insert-to-stack-act-on-pre-op-not-current-op-lc-227
				- Universal Calculator — LC 224 / 227 / 772 
					- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#2-5-universal-calculator-lc-224-227-772
					- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.html#2-universal-calculator--lc-224--227--772-
						- 224
						- 227
						- 772
				- 394
				- 224
				- 772
				- brack match
					- 20
					- 1249
					- 921
					- 32
				- Sum of Subarray Minimums / ranges !!
					- 907
					- 2104
		- 2 pointers
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
		 	- get nodes !!!
		 		- depth
		 		- height
		 		- distance
			- 2049
			- 990
			- 652
			- 388
			- 538
			- 662
			- 663
			- 737
			- Print Binary Tree
				- 655
			- Serialize and Deserialize
				- 297
				- 449
			- paths
				- 112
				- 113
				- 129
			- Binary Tree Paths
				- 257
			- Evaluate Division
				- 399
			- Split BST
				- 776
			- Delete Node in a BST
				— 450
			- N-ary Tree Post-Order Value Aggregation
				- 559
				- 3965
			- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
				- 606
				- 536
			- Bidirectional Graph with Direction Tracking
				- 1466
		- BFS
			- 126
			- 1091
			- 623
			- Level BFS wires the next links
				- 116
				- 117
			- Route-Level BFS
				- 815
			- BFS on Abstract Graph (Number Decomposition)
				- 279
			- Tree -> graph + BFS
				- 742
			- BFS Leaf Trimming
				- 310
			- topological sort
				- 207
				- 1361
				- 269
				- 444
				- 1136
				- 802
				- 310
			- Parent map + BFS radiating outward
				- 863
		- 2 pointers
			- 31 (Next Permutation)
			- 647
			- 2104 (mono stack)
			- 42
			- 680
			- 88
		- DP
			- 1D DP
			- 2D DP
			- 數位 DP
				- 233
				- 357
				- 600
				- 902
				- 1012
				- 2376
			- Palindrome Substring DP 
				- 5
			- Combinations
				- Problem asks for “number of ways” without considering order
			- Permutations
				- Problem asks for different sequences/orderings
			- Combinations VS Permutations VS 0/1 Knapsack  VS unboud  0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- Longest Increasing Subsequence (LIS)
			- Longest Common Subsequence
			- (0/1 Knapsack DP)
			- decode way
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- bounded Knapsack
				- 「每個東西最多 k 次」→ 二進位拆分後套 0/1
				- https://yennj12.js.org/CS_basics/cheatsheets/knapsack_01_zh.zh.html#1-5-%E4%B8%89%E7%A8%AE%E8%83%8C%E5%8C%85%E7%9A%84%E5%AE%8C%E6%95%B4%E5%B0%8D%E7%85%A7
				- 2585
				- 1774
			- DP on tree
				- 124
				- 337
				- 1130
				- 2246
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
				- 72
			- linear DP
			- 2 states DP
			- Unbounded Knapsack VS Knapsack DP
			- Kadane’s algo
					- 918
						- 環狀最大子陣列（LC 918)
					- 1186
					- 2 state Kadane
						- 714
					- 2 D Kadane
						- 221
		- set
			- 187
			- 532
			- 380
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
			- 93
		- linked list
			- 92
			- 19
			- 138
			- 430
			- 1171
			- 反轉-k-個節點的輔助函式模式
				- LC 92、LC 25、LC 24、LC 206
				- https://yennj12.js.org/CS_basics/cheatsheets/linked_list.zh.html#%E5%8F%8D%E8%BD%89-k-%E5%80%8B%E7%AF%80%E9%BB%9E%E7%9A%84%E8%BC%94%E5%8A%A9%E5%87%BD%E5%BC%8F%E6%A8%A1%E5%BC%8F-
				- LC 725
		- tree
			- https://yennj12.js.org/CS_basics/cheatsheets/lc_pattern.html#tree-modification-lc-226
				- 114 !!!
			- 1644
			- 1650
			- 1676
		- topo sort
			- 1136
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 239
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort






# 2026-09-25

- TODO:
	- `must_lc_list.md` -> done

	- LC Top 100 like
		- https://leetcode.com/studyplan/top-100-liked/
			- backtrack (done)
			- binary search (done)
			- binary tree (done)
			- dp (done)
			- graph (done)
			- greedy (done)
			- hashing (done)
			- heap (done)
			- linked list (done)
			- matrix (done)
			- slide window (done)
			- stack (done)
			- 2 pointers (ing)


	- classics_lc_hard.txt
		- review chearsheet:
			- https://github.com/yennanliu/CS_basics/pull/140
				- dp_bitmask.md

	- LC weekly
		- `data/lc_weekly/lc_weekly_gpt.md`
			- Weekly Contest 520 (ing)
				- https://leetcode.com/contest/weekly-contest-520/
		- LC docs contest
			- https://leetcode.doocs.org/contest/


		- `scan` (ONLY idea, no implement)
			- 第 258 场周赛(2021-09-12 10:30, 90 分钟) 参赛人数 4519
			- weekly 261 (done)
			- weekly 262 (done)
			- weekly 263 (done)
			- weekly 264 (ing)
				- https://leetcode.com/contest/weekly-contest-264

						- 2048 (ing) -> note, again!!





	- neetcode 150
	- review all `cheatsheets`


- LeetCode Pattern Guide
	- https://yennj12.js.org/CS_basics/cheatsheets/lc_pattern.zh.html
		- `🔹 7. 堆積與優先佇列`














- python_trick.md
	- https://yennj12.js.org/CS_basics/cheatsheets/python_trick.zh.html
		- `2) LC Example`
		- `多重 key 的 tuple 排序：key=lambda x: (x[0], x[1])`


- stack_expression_parsing
	- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.zh.html
		- to review: `general form`

- time_space_complexity.md


- review `all recent updated cheatsheets`
	- git commit msg



- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md
  - Heap.md
  - set.md
  - 2_pointers.md
  - bfs.md
  - Binary Search.md
  - dfs.md
  - stack.md

  - prefix_sum.md
  - dp_string.md
  - Python Tricks & Idioms.md
  - Sliding Window.md
  - Intervals.md
  - strings.md (?)
  - complexity_cheatsheet.md
  - lc_pattern (again)
  - topology_sorting.md
		- Template 7: Tree Centroid Finding (Leaf Trimming for Undirected Trees): again
	- Linked List.md
		- `1-1-6) 反轉串列中間的 N 個節點（以 start, end 表示區間）（遞迴） — LC 92`
  - dp.md
  - dp_examples.md
  - bit_manipulation.zh.html (again)
  - dp_string.md
		- `Valid Parenthesis String Pattern (LC 678)`
		- `LC 678 - Valid Parenthesis String` DP again
	- dp_bitmask.md
		- again
	- knapsack_01_zh.md
	- dp_monotonic_stack.zh.html
	- bit_manipulation_examples.zh.html
		- again
	- recursion_to_dp.zh.html
		- again
	- kadane_algorithm.md
	- Difference Array.md
	- Topological Sorting — Worked Examples
	- linked_list_examples.md
	- Matrix / 2D Grid.md
	- backtrack.zh.html
	- stack_expression_parsing
	- greedy_examples.zh.html
	- Sorting Algorithms.md
	- dp_pattern.md
	- Monotonic Queue.md
	- binary tree.md


	






- Others
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- scanning_line
		- prefix sum
		- Difference array
			- 3964
		- Binary Search
			- 35
			- 34
			- find peak
				- 162
				- 852
			- Minimize the Maximum
				- 2616
			- recursive
				- 704
			- Binary Search on Answer Space
				- 410
		- stack
			- 1963
			- Delay-Insert to Stack (act on pre_op, not current op)
				- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#1-5-delay-insert-to-stack-act-on-pre-op-not-current-op-lc-227
				- Universal Calculator — LC 224 / 227 / 772 
					- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#2-5-universal-calculator-lc-224-227-772
					- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.html#2-universal-calculator--lc-224--227--772-
						- 224
						- 227
						- 772
				- 394
				- 224
				- 772
				- brack match
					- 20
					- 1249
					- 921
					- 32
				- Sum of Subarray Minimums / ranges !!
					- 907
					- 2104
		- 2 pointers
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
		 	- get nodes !!!
		 		- depth
		 		- height
		 		- distance
			- 2049
			- 990
			- 652
			- 388
			- 538
			- 662
			- 663
			- 737
			- Print Binary Tree
				- 655
			- Serialize and Deserialize
				- 297
				- 449
			- paths
				- 112
				- 113
				- 129
			- Binary Tree Paths
				- 257
			- Evaluate Division
				- 399
			- Split BST
				- 776
			- Delete Node in a BST
				— 450
			- N-ary Tree Post-Order Value Aggregation
				- 559
				- 3965
			- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
				- 606
				- 536
			- Bidirectional Graph with Direction Tracking
				- 1466
		- BFS
			- 126
			- 1091
			- 623
			- Level BFS wires the next links
				- 116
				- 117
			- Route-Level BFS
				- 815
			- BFS on Abstract Graph (Number Decomposition)
				- 279
			- Tree -> graph + BFS
				- 742
			- BFS Leaf Trimming
				- 310
			- topological sort
				- 207
				- 1361
				- 269
				- 444
				- 1136
				- 802
				- 310
			- Parent map + BFS radiating outward
				- 863
		- 2 pointers
			- 31 (Next Permutation)
			- 647
			- 2104 (mono stack)
			- 42
			- 680
			- 88
		- DP
			- 1D DP
			- 2D DP
			- 數位 DP
				- 233
				- 357
				- 600
				- 902
				- 1012
				- 2376
			- Palindrome Substring DP 
				- 5
			- Combinations
				- Problem asks for “number of ways” without considering order
			- Permutations
				- Problem asks for different sequences/orderings
			- Combinations VS Permutations VS 0/1 Knapsack  VS unboud  0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
				```
				(OK)

				Combinations — order does NOT matter
					LC 518 — Coin Change II
					LC 39 — Combination Sum
					LC 40 — Combination Sum II
				
				Permutations — order DOES matter
					LC 377 — Combination Sum IV
					LC 46 — Permutations
					LC 47 — Permutations II
				
				0/1 Knapsack — each item can be used at most once
					LC 416 — Partition Equal Subset Sum
					LC 494 — Target Sum
					LC 1049 — Last Stone Weight II
				
				Unbounded Knapsack — each item can be used unlimited times
					LC 322 — Coin Change
					LC 518 — Coin Change II
					LC 279 — Perfect Squares
				```
				```
				Combinations
		     → order doesn't matter
		     → coin/item loop OUTSIDE

			  Permutations
			    → order matters
			    → amount/target loop OUTSIDE

			0/1 Knapsack
			    → use each item ONCE
			    → usually iterate capacity BACKWARD

			Unbounded Knapsack
			    → reuse item
			    → usually iterate capacity FORWARD
				```
			- Longest Increasing Subsequence (LIS)
			- Longest Common Subsequence
			- (0/1 Knapsack DP)
			- decode way
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- bounded Knapsack
				- 「每個東西最多 k 次」→ 二進位拆分後套 0/1
				- https://yennj12.js.org/CS_basics/cheatsheets/knapsack_01_zh.zh.html#1-5-%E4%B8%89%E7%A8%AE%E8%83%8C%E5%8C%85%E7%9A%84%E5%AE%8C%E6%95%B4%E5%B0%8D%E7%85%A7
				- 2585
				- 1774
			- DP on tree
				- 124
				- 337
				- 1130
				- 2246
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
				- 72
			- linear DP
			- 2 states DP
			- Unbounded Knapsack VS Knapsack DP
			- Kadane’s algo
					- 918
						- 環狀最大子陣列（LC 918)
					- 1186
					- 2 state Kadane
						- 714
					- 2 D Kadane
						- 221
		- set
			- 187
			- 532
			- 380
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
			- 93
		- linked list
			- 92
			- 19
			- 138
			- 430
			- 1171
			- 反轉-k-個節點的輔助函式模式
				- LC 92、LC 25、LC 24、LC 206
				- https://yennj12.js.org/CS_basics/cheatsheets/linked_list.zh.html#%E5%8F%8D%E8%BD%89-k-%E5%80%8B%E7%AF%80%E9%BB%9E%E7%9A%84%E8%BC%94%E5%8A%A9%E5%87%BD%E5%BC%8F%E6%A8%A1%E5%BC%8F-
				- LC 725
		- tree
			- https://yennj12.js.org/CS_basics/cheatsheets/lc_pattern.html#tree-modification-lc-226
				- 114 !!!
			- 1644
			- 1650
			- 1676
		- topo sort
			- 1136
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 239
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort





# 2026-09-21

- TODO:
	- `must_lc_list.md` -> done

	- LC Top 100 like
		- https://leetcode.com/studyplan/top-100-liked/
			- backtrack (done)
			- binary search (done)
			- binary tree (done)
			- dp (done)
			- graph (ing)
			- greedy (pass)
			- hashing (done)
			- heap (done)
			- linked list (done)
			- matrix (ing)


	- classics_lc_hard.txt
		- review chearsheet:
			- https://github.com/yennanliu/CS_basics/pull/140
				- dp_bitmask.md

	- LC weekly
		- `data/lc_weekly/lc_weekly_gpt.md`
			- Weekly Contest 519 (done)
				- https://leetcode.com/contest/weekly-contest-519/
		- LC docs contest
			- https://leetcode.doocs.org/contest/


		- `scan` (ONLY idea, no implement)
			- 第 258 场周赛(2021-09-12 10:30, 90 分钟) 参赛人数 4519
			- weekly 261 (done)
			- weekly 262 (done)
			- weekly 263 (ing)
				- https://leetcode.com/contest/weekly-contest-263
					- 2043 (ok)



 	- blind 150 (doing)

 	- blind 75 (done)


		- stack

	- neetcode 150
	- review all `cheatsheets`

	

- binary tree.md




- python_trick.md
	- https://yennj12.js.org/CS_basics/cheatsheets/python_trick.zh.html
		- `2) LC Example`
		- `多重 key 的 tuple 排序：key=lambda x: (x[0], x[1])`









- stack_expression_parsing
	- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.zh.html
		- to review: `general form`

- time_space_complexity.md


- review `all recent updated cheatsheets`
	- git commit msg



- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md
  - Heap.md
  - set.md
  - 2_pointers.md
  - bfs.md
  - Binary Search.md
  - dfs.md
  - stack.md

  - prefix_sum.md
  - dp_string.md
  - Python Tricks & Idioms.md
  - Sliding Window.md
  - Intervals.md
  - strings.md (?)
  - complexity_cheatsheet.md
  - lc_pattern (again)
  - topology_sorting.md
		- Template 7: Tree Centroid Finding (Leaf Trimming for Undirected Trees): again
	- Linked List.md
		- `1-1-6) 反轉串列中間的 N 個節點（以 start, end 表示區間）（遞迴） — LC 92`
  - dp.md
  - dp_examples.md
  - bit_manipulation.zh.html (again)
  - dp_string.md
		- `Valid Parenthesis String Pattern (LC 678)`
		- `LC 678 - Valid Parenthesis String` DP again
	- dp_bitmask.md
		- again
	- knapsack_01_zh.md
	- dp_monotonic_stack.zh.html
	- bit_manipulation_examples.zh.html
		- again
	- recursion_to_dp.zh.html
		- again
	- kadane_algorithm.md
	- Difference Array.md
	- Topological Sorting — Worked Examples
	- linked_list_examples.md
	- Matrix / 2D Grid.md
	- backtrack.zh.html
	- stack_expression_parsing
	- greedy_examples.zh.html
	- Sorting Algorithms.md
	- dp_pattern.md
	- Monotonic Queue.md



	






- Others
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- scanning_line
		- prefix sum
		- Difference array
			- 3964
		- Binary Search
			- 35
			- 34
			- find peak
				- 162
				- 852
			- Minimize the Maximum
				- 2616
			- recursive
				- 704
			- Binary Search on Answer Space
				- 410
		- stack
			- 1963
			- Delay-Insert to Stack (act on pre_op, not current op)
				- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#1-5-delay-insert-to-stack-act-on-pre-op-not-current-op-lc-227
				- Universal Calculator — LC 224 / 227 / 772 
					- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#2-5-universal-calculator-lc-224-227-772
					- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.html#2-universal-calculator--lc-224--227--772-
						- 224
						- 227
						- 772
				- 394
				- 224
				- 772
				- brack match
					- 20
					- 1249
					- 921
					- 32
				- Sum of Subarray Minimums / ranges !!
					- 907
					- 2104
		- 2 pointers
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
		 	- get nodes !!!
		 		- depth
		 		- height
		 		- distance
			- 2049
			- 990
			- 652
			- 388
			- 538
			- 662
			- 663
			- 737
			- Print Binary Tree
				- 655
			- Serialize and Deserialize
				- 297
				- 449
			- paths
				- 112
				- 113
				- 129
			- Binary Tree Paths
				- 257
			- Evaluate Division
				- 399
			- Split BST
				- 776
			- Delete Node in a BST
				— 450
			- N-ary Tree Post-Order Value Aggregation
				- 559
				- 3965
			- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
				- 606
				- 536
			- Bidirectional Graph with Direction Tracking
				- 1466
		- BFS
			- 126
			- 1091
			- 623
			- Level BFS wires the next links
				- 116
				- 117
			- Route-Level BFS
				- 815
			- BFS on Abstract Graph (Number Decomposition)
				- 279
			- Tree -> graph + BFS
				- 742
			- BFS Leaf Trimming
				- 310
			- topological sort
				- 207
				- 1361
				- 269
				- 444
				- 1136
				- 802
				- 310
			- Parent map + BFS radiating outward
				- 863
		- 2 pointers
			- 31 (Next Permutation)
			- 647
			- 2104 (mono stack)
			- 42
			- 680
			- 88
		- DP
			- 1D DP
			- 2D DP
			- 數位 DP
				- 233
				- 357
				- 600
				- 902
				- 1012
				- 2376
			- Palindrome Substring DP 
				- 5
			- Combinations
				- Problem asks for “number of ways” without considering order
			- Permutations
				- Problem asks for different sequences/orderings
			- Combinations VS Permutations VS 0/1 Knapsack  VS unboud  0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
				```
				(OK)

				Combinations — order does NOT matter
					LC 518 — Coin Change II
					LC 39 — Combination Sum
					LC 40 — Combination Sum II
				
				Permutations — order DOES matter
					LC 377 — Combination Sum IV
					LC 46 — Permutations
					LC 47 — Permutations II
				
				0/1 Knapsack — each item can be used at most once
					LC 416 — Partition Equal Subset Sum
					LC 494 — Target Sum
					LC 1049 — Last Stone Weight II
				
				Unbounded Knapsack — each item can be used unlimited times
					LC 322 — Coin Change
					LC 518 — Coin Change II
					LC 279 — Perfect Squares
				```
				```
				Combinations
		     → order doesn't matter
		     → coin/item loop OUTSIDE

			  Permutations
			    → order matters
			    → amount/target loop OUTSIDE

			0/1 Knapsack
			    → use each item ONCE
			    → usually iterate capacity BACKWARD

			Unbounded Knapsack
			    → reuse item
			    → usually iterate capacity FORWARD
				```
			- Longest Increasing Subsequence (LIS)
			- Longest Common Subsequence
			- (0/1 Knapsack DP)
			- decode way
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- bounded Knapsack
				- 「每個東西最多 k 次」→ 二進位拆分後套 0/1
				- https://yennj12.js.org/CS_basics/cheatsheets/knapsack_01_zh.zh.html#1-5-%E4%B8%89%E7%A8%AE%E8%83%8C%E5%8C%85%E7%9A%84%E5%AE%8C%E6%95%B4%E5%B0%8D%E7%85%A7
				- 2585
				- 1774
			- DP on tree
				- 124
				- 337
				- 1130
				- 2246
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
				- 72
			- linear DP
			- 2 states DP
			- Unbounded Knapsack VS Knapsack DP
			- Kadane’s algo
					- 918
						- 環狀最大子陣列（LC 918)
					- 1186
					- 2 state Kadane
						- 714
					- 2 D Kadane
						- 221
		- set
			- 187
			- 532
			- 380
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
			- 93
		- linked list
			- 92
			- 19
			- 138
			- 430
			- 1171
			- 反轉-k-個節點的輔助函式模式
				- LC 92、LC 25、LC 24、LC 206
				- https://yennj12.js.org/CS_basics/cheatsheets/linked_list.zh.html#%E5%8F%8D%E8%BD%89-k-%E5%80%8B%E7%AF%80%E9%BB%9E%E7%9A%84%E8%BC%94%E5%8A%A9%E5%87%BD%E5%BC%8F%E6%A8%A1%E5%BC%8F-
				- LC 725
		- tree
			- https://yennj12.js.org/CS_basics/cheatsheets/lc_pattern.html#tree-modification-lc-226
				- 114 !!!
			- 1644
			- 1650
			- 1676
		- topo sort
			- 1136
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 239
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort









# 2026-09-17

- TODO:
	- `must_lc_list.md` -> done

	- LC Top 100 like
		- https://leetcode.com/studyplan/top-100-liked/
			- backtrack (done)
			- binary search (done)
			- binary tree (done)
			- dp (done)
			- graph (ing)
			- greedy (pass)
			- hashing (done)
			- heap (ing)


	- classics_lc_hard.txt
		- review chearsheet:
			- https://github.com/yennanliu/CS_basics/pull/140
				- dp_bitmask.md

	- LC weekly
		- `data/lc_weekly/lc_weekly_gpt.md`
			- Weekly Contest 518 (doing)
				- https://leetcode.com/contest/weekly-contest-518/
		- LC docs contest
			- https://leetcode.doocs.org/contest/


		- `scan` (ONLY idea, no implement)
			- 第 258 场周赛(2021-09-12 10:30, 90 分钟) 参赛人数 4519
			- weekly 260
				- https://leetcode.com/contest/weekly-contest-260/
					- LC 2002
					- LC 2012
					- LC 2017

					- LC 2018 (note: Slot Partitioning)

			- weekly 261
				- https://leetcode.com/contest/weekly-contest-261
					- LC 2028
					- LC 2029


 	- blind 150 (doing)

 	- blind 75 (done)


		- stack

	- neetcode 150
	- review all `cheatsheets`


- dp_pattern.md
	- https://yennj12.js.org/CS_basics/cheatsheets/dp_pattern.zh.html
		- again: `10. 數位 DP`
		- progress: `LC 44 vs LC 10 — 只差這兩行`
 


- stack_expression_parsing
	- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.zh.html


	
- backtrack.zh.html
	- `Template 2: start_idx — i vs i + 1`
		- https://yennj12.js.org/CS_basics/cheatsheets/backtrack.zh.html





- time_space_complexity.md

- binary tree.md

- greedy.md

- Sorting Algorithms.md

- Monotonic Queue.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- `2) LC Example`






- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md
  - Heap.md
  - set.md
  - 2_pointers.md
  - bfs.md
  - Binary Search.md
  - dfs.md
  - stack.md

  - prefix_sum.md
  - dp_string.md
  - Python Tricks & Idioms.md
  - Sliding Window.md
  - Intervals.md
  - strings.md (?)
  - complexity_cheatsheet.md
  - lc_pattern (again)
  - topology_sorting.md
		- Template 7: Tree Centroid Finding (Leaf Trimming for Undirected Trees): again
	- Linked List.md
		- `1-1-6) 反轉串列中間的 N 個節點（以 start, end 表示區間）（遞迴） — LC 92`
  - dp.md
  - dp_examples.md
  - bit_manipulation.zh.html (again)
  - dp_string.md
		- `Valid Parenthesis String Pattern (LC 678)`
		- `LC 678 - Valid Parenthesis String` DP again
	- dp_bitmask.md
		- again
	- knapsack_01_zh.md
	- dp_monotonic_stack.zh.html
	- bit_manipulation_examples.zh.html
		- again
	- recursion_to_dp.zh.html
		- again
	- kadane_algorithm.md
	- Difference Array.md
	- Topological Sorting — Worked Examples
	- linked_list_examples.md
	- Matrix / 2D Grid.md




- Others
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- scanning_line
		- prefix sum
		- Difference array
			- 3964
		- Binary Search
			- 35
			- 34
			- find peak
				- 162
				- 852
			- Minimize the Maximum
				- 2616
			- recursive
				- 704
			- Binary Search on Answer Space
				- 410
		- stack
			- 1963
			- Delay-Insert to Stack (act on pre_op, not current op)
				- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#1-5-delay-insert-to-stack-act-on-pre-op-not-current-op-lc-227
				- Universal Calculator — LC 224 / 227 / 772 
					- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#2-5-universal-calculator-lc-224-227-772
					- https://yennj12.js.org/CS_basics/cheatsheets/stack_expression_parsing.html#2-universal-calculator--lc-224--227--772-
						- 224
						- 227
						- 772
				- 394
				- 224
				- 772
				- brack match
					- 20
					- 1249
					- 921
					- 32
				- Sum of Subarray Minimums / ranges !!
					- 907
					- 2104
		- 2 pointers
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
		 	- get nodes !!!
		 		- depth
		 		- height
		 		- distance
			- 2049
			- 990
			- 652
			- 388
			- 538
			- 662
			- 663
			- 737
			- Print Binary Tree
				- 655
			- Serialize and Deserialize
				- 297
				- 449
			- paths
				- 112
				- 113
				- 129
			- Binary Tree Paths
				- 257
			- Evaluate Division
				- 399
			- Split BST
				- 776
			- Delete Node in a BST
				— 450
			- N-ary Tree Post-Order Value Aggregation
				- 559
				- 3965
			- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
				- 606
				- 536
			- Bidirectional Graph with Direction Tracking
				- 1466
		- BFS
			- 126
			- 1091
			- 623
			- Level BFS wires the next links
				- 116
				- 117
			- Route-Level BFS
				- 815
			- BFS on Abstract Graph (Number Decomposition)
				- 279
			- Tree -> graph + BFS
				- 742
			- BFS Leaf Trimming
				- 310
			- topological sort
				- 207
				- 1361
				- 269
				- 444
				- 1136
				- 802
				- 310
			- Parent map + BFS radiating outward
				- 863
		- 2 pointers
			- 31 (Next Permutation)
			- 647
			- 2104 (mono stack)
			- 42
			- 680
			- 88
		- DP
			- 1D DP
			- 2D DP
			- 數位 DP
				- 233
				- 357
				- 600
				- 902
				- 1012
				- 2376
			- Palindrome Substring DP 
				- 5
			- Combinations
				- Problem asks for “number of ways” without considering order
			- Permutations
				- Problem asks for different sequences/orderings
			- Combinations VS Permutations VS 0/1 Knapsack  VS unboud  0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
				```
				(OK)

				Combinations — order does NOT matter
					LC 518 — Coin Change II
					LC 39 — Combination Sum
					LC 40 — Combination Sum II
				
				Permutations — order DOES matter
					LC 377 — Combination Sum IV
					LC 46 — Permutations
					LC 47 — Permutations II
				
				0/1 Knapsack — each item can be used at most once
					LC 416 — Partition Equal Subset Sum
					LC 494 — Target Sum
					LC 1049 — Last Stone Weight II
				
				Unbounded Knapsack — each item can be used unlimited times
					LC 322 — Coin Change
					LC 518 — Coin Change II
					LC 279 — Perfect Squares
				```
				```
				Combinations
		     → order doesn't matter
		     → coin/item loop OUTSIDE

			  Permutations
			    → order matters
			    → amount/target loop OUTSIDE

			0/1 Knapsack
			    → use each item ONCE
			    → usually iterate capacity BACKWARD

			Unbounded Knapsack
			    → reuse item
			    → usually iterate capacity FORWARD
				```
			- Longest Increasing Subsequence (LIS)
			- Longest Common Subsequence
			- (0/1 Knapsack DP)
			- decode way
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- bounded Knapsack
				- 「每個東西最多 k 次」→ 二進位拆分後套 0/1
				- https://yennj12.js.org/CS_basics/cheatsheets/knapsack_01_zh.zh.html#1-5-%E4%B8%89%E7%A8%AE%E8%83%8C%E5%8C%85%E7%9A%84%E5%AE%8C%E6%95%B4%E5%B0%8D%E7%85%A7
				- 2585
				- 1774
			- DP on tree
				- 124
				- 337
				- 1130
				- 2246
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
				- 72
			- linear DP
			- 2 states DP
			- Unbounded Knapsack VS Knapsack DP
			- Kadane’s algo
					- 918
						- 環狀最大子陣列（LC 918)
					- 1186
					- 2 state Kadane
						- 714
					- 2 D Kadane
						- 221
		- set
			- 187
			- 532
			- 380
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
			- 19
			- 138
			- 430
			- 1171
			- 反轉-k-個節點的輔助函式模式
				- LC 92、LC 25、LC 24、LC 206
				- https://yennj12.js.org/CS_basics/cheatsheets/linked_list.zh.html#%E5%8F%8D%E8%BD%89-k-%E5%80%8B%E7%AF%80%E9%BB%9E%E7%9A%84%E8%BC%94%E5%8A%A9%E5%87%BD%E5%BC%8F%E6%A8%A1%E5%BC%8F-
				- LC 725
		- tree
			- https://yennj12.js.org/CS_basics/cheatsheets/lc_pattern.html#tree-modification-lc-226
				- 114 !!!
			- 1644
			- 1650
			- 1676
		- topo sort
			- 1136
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 239
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-22

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
		- arrays & hashing (ok)
		- 2 pointers (ok)
		- 1D DP (ok)
		- slide window (ok)
		- 2D DP (doing)


		- stack

	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC


- Binary Search.md
	- `Example 1: LC 410 - Split Array Largest Sum`

- binary tree.md

- dp.md
	- `String DP Patterns`

- dfs.md
	- `2) LC Example`

- stack.md
	- `2) LeetCode Examples`

- Sliding Window.md
	- `1.2) Universal Sliding Window Template`

- topology_sorting.md

- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- `2) LC Example`

- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md
  - Heap.md
  - set.md
  - 2_pointers.md
  - bfs.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 515 (doing)
			- https://leetcode.com/contest/weekly-contest-515/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- Binary Search
			- 35
			- 34
			- recursive
				- 704
			- Binary Search on Answer Space
				- 410
		- stack
			- 1963
			- Delay-Insert to Stack (act on pre_op, not current op)
				- https://yennj12.js.org/CS_basics/cheatsheets/stack.html#1-5-delay-insert-to-stack-act-on-pre-op-not-current-op-lc-227
				- 227
				- 394
				- 224
				- 772
		- 2 pointers
			- 986
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
			- 2049
			- 990
			- 652
			- 388
			- 538
				- N-ary Tree Post-Order Value Aggregation
					- 559
					- 3965
				- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
					- 606
					- 536
				- Bidirectional Graph with Direction Tracking
					- 1466
		- BFS
			- 126
			- 1091
			- 623
			- Level BFS wires the next links
				- 116
				- 117
			- Route-Level BFS
				- 815
			- BFS on Abstract Graph (Number Decomposition)
				- 279
			- Tree -> graph + BFS
				- 742
			- BFS Leaf Trimming
				- 310
			- topological sort
				- 207
			- Parent map + BFS radiating outward
				- 863
		- 2 pointers
			- 524
			- 809
			- 31 (Next Permutation)
			- 647
			- 2104 (mono stack)
			- 42
			- 680
			- 88
		- DP
			- 1D DP
				- 91
			- 2D DP
				- 1143
				- 72
			- 161
			- 139
			- Combinations
				- Problem asks for “number of ways” without considering order
				- 518
			- Permutations
				- Problem asks for different sequences/orderings
				- 377
			- Combinations VS Permutations !!!
			- Combinations VS Permutations VS 0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- (0/1 Knapsack DP)
				- 416
				- 494
				- 1049
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- DP on tree
				- 337
				- 124
				- 979
				- 968
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
			- Unbounded Knapsack VS Knapsack DP
		- set
			- 187
			- 532
			- 380
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
			- 239
			- 622
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-21

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
		- arrays & hashing (ok)
		- 2 pointers (ok)
		- 1D DP (ok)
		- slide window (ok)
		- 2D DP (doing)


		- stack

	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC

- queue.md
	- `LC Examples`

- set.md
	- `2-4) Happy Number — LC 202`

- dp.md
	- `String DP Patterns`

- bfs.md
	- `LC Examples`

- dfs.md
	- `2) LC Example`


- 2_pointers.md
	- `2-6) Palindromic Substrings — LC 647`

- stack.md

- Sliding Window.md
	- `1.2) Universal Sliding Window Template`

- topology_sorting.md

- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- `2) LC Example`

- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md
  - Heap.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- 2 pointers
			- Exactly K Problems (At Most K Transformation) -
				- Exactly K = At Most K - At Most (K-1) 
					- 992
					- 2062
			- “Exactly K”  VS "at most K"
				- https://yennj12.js.org/CS_basics/cheatsheets/sliding_window.html#pattern-recognition-when-to-use-this-technique
		- DFS
			- 2049
			- 990
			- 652
			- 388
			- 538
				- N-ary Tree Post-Order Value Aggregation
					- 559
					- 3965
				- DFS that Returns a String / Consumes a String (Tree ⟷ String Codec)
					- 606
					- 536
				- Bidirectional Graph with Direction Tracking
					- 1466
		- BFS
			- 815
		- 2 pointers
			- 524
			- 809
			- 31 (Next Permutation)
		- DP
			- 1D DP
				- 91
			- 2D DP
				- 1143
				- 72
			- 161
			- 139
			- Combinations
				- Problem asks for “number of ways” without considering order
				- 518
			- Permutations
				- Problem asks for different sequences/orderings
				- 377
			- Combinations VS Permutations !!!
			- Combinations VS Permutations VS 0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- (0/1 Knapsack DP)
				- 416
				- 494
				- 1049
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- DP on tree
				- 337
				- 124
				- 979
				- 968
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
			- Unbounded Knapsack VS Knapsack DP
		- set
			- 187
			- 532
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1492
			- 1353
			- 1481
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort


# 2026-08-20

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
		- 1D DP (done)
		- 2D DP (doing)
	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC


- Heap.md
	- `2-8) Maximum Frequency Stack — LC 895`

- queue.md
	- `LC Examples`

- set.md
	- `2-4) Happy Number — LC 202`

- dp.md
	- `String DP Patterns`

- bfs.md
	- `LC Examples`

- dfs.md
	- `Pattern 7: Boundary Elimination (2-Pass DFS) — LC 1254`


- 2_pointers.md
	- `2) LC Example`

- stack.md

- topology_sorting.md


- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- `2) LC Example`

- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- BFS
			- 127
			- 815
			- 1530
			- 863
			- 785
		- 2_pointers
			- 567
			- 524
			- 809
			- 31
		- DP
			- 1D DP
				- 91
			- 2D DP
				- 1143
				- 72
			- 161
			- 139
			- Combinations
				- Problem asks for “number of ways” without considering order
				- 518
			- Permutations
				- Problem asks for different sequences/orderings
				- 377
			- Combinations VS Permutations !!!
			- Combinations VS Permutations VS 0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- (0/1 Knapsack DP)
				- 416
				- 494
				- 1049
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- DP on tree
				- 337
				- 124
				- 979
				- 968
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
			- Unbounded Knapsack VS Knapsack DP
		- set
			- 187
			- 532
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 373
			- 1353
			- 264
			- 1647
			- 2406
			- 621
			- 1405, 767
			- 871
			- cool down
				- 358
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
				- 218
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-19

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
		- 1D DP (done)
		- 2D DP (doing)
	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC


- Heap.md
	- `Template 1: Top K Elements Pattern — LC 215`

- queue.md
	- `LC Examples`

- set.md
	- `2-4) Happy Number — LC 202`


- dp.md
	- `String DP Patterns`

- 2_pointers.md
	- `0-2-6) Pattern Matching with Character Type Constraints (CamelCase Matching)`

- bfs.md
	- `Pattern 4.5: DFS + Multi-Source BFS (Island Expansion) — LC 934`


- stack.md

- topology_sorting.md


- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example

- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- BFS
			- 662
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- 2_pointers
			- 567
			- 524
		- DP
			- 1D DP
				- 91
			- 2D DP
				- 1143
				- 72
			- 161
			- 139
			- Combinations
				- Problem asks for “number of ways” without considering order
				- 518
			- Permutations
				- Problem asks for different sequences/orderings
				- 377
			- Combinations VS Permutations !!!
			- Combinations VS Permutations VS 0/1 Knapsack !!!
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- Kadane’s algo
				- 53
				- 152
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- (0/1 Knapsack DP)
				- 416
				- 494
				- 1049
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- DP on tree
				- 337
				- 124
				- 979
				- 968
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
			- Unbounded Knapsack VS Knapsack DP
		- set
			- 187
			- 532
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-18

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC


- Heap.md
	- `Template 1: Top K Elements Pattern — LC 215`

- queue.md
	- `LC Examples`

- set.md
	- `2-4) Happy Number — LC 202`


- dp.md
	- `Deep Dive: 0/1 Knapsack & Subset Sum Pattern 🎒`


- 2_pointers.md
	- `0-2-6) Pattern Matching with Character Type Constraints (CamelCase Matching)`


- stack.md

- topology_sorting.md


- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example

- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md
  - dp_pattern.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- 2_pointers
			- 567
			- 524
		- DP
			- AGAIN !!!
				- `Ultimate Cheat Sheet: When to Use Which Pattern` IN dp.md
					- 0/1 Knapsack pattern
				- https://yennj12.js.org/CS_basics/cheatsheets/dp.html#code-templates-by-pattern
			- 1D DP
				- 91
			- 2D DP
				- 1143
				- 72
			- 161
			- 139
			- Kadane’s algo
				- 53
				- 152
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- (0/1 Knapsack DP)
				- 416
				- 494
			- Unbounded Knapsack
				- 322
				- 518
				- 139
				- 140
			- DP on tree
				- 337
				- 124
				- 979
				- 968
			- Wildcard / Regex Pattern Matching DP ⭐
				- 44
				- 10
				- 97
			- Unbounded Knapsack VS Knapsack DP
		- set
			- 187
			- 532
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-17

- TODO:
	- `must_lc_list.md` (1st done)
		- Backtracking (pass)
		- DP (pass)
		- Greedy

		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`

	- Weekly Contest 514 -> review, add LC


- Heap.md
	- `Template 1: Top K Elements Pattern — LC 215`

- queue.md
	- `LC Examples`

- set.md
	- `2-4) Happy Number — LC 202`

- dp.md
	- `4. Longest Common Subsequence (LCS)`

- dp_pattern.md

- stack.md

- topology_sorting.md


- Linked List.md

- Monotonic Queue.md

- Monotonic stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example



- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md
  - Graph.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 1143, 72
		- 663,508
		- 701,450
		- DP
			- Kadane’s algo
				- 53
				- 152
			- Longest Increasing Subsequence (LIS)
				- 300
			- Longest Common Subsequence
				- 1143
				- 72
				- 583
			- 416,494 (0/1 Knapsack)
				- 0/1 knapsack DP
		- set
			- 187
			- 532
		- graph
			- 742
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
			- lazy delete
				- 3092
				- 480
				- 1825
				- 1353
				- 239
			- Frequency Uniqueness Template (Greedy + Heap/HashSet)
				- 1647
				- 1481
			- 2 heap
				- 1438
		- interval
			- 729
			- 731
			- 732
			- 1024
		- queue
			- 341
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort


# 2026-08-16

- TODO:
	- `must_lc_list.md` (doing)
		- DFS
		
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`

- Graph.md
	- `2) LC Example`

- topology_sorting.md

- Heap.md


- stack.md


- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example



- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md
  - BST.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- graph
			- 743
			- 797
			- 787
			- 947
			- DFS on a Weighted (Ratio) Graph
				- 399
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- 449
			- 538
			- https://yennj12.js.org/CS_basics/cheatsheets/bst.html#similar-problems
			- split BST
				- 776
			- delete node in bst
				- 450
			- trim bst
				- 669
			- insert into bst
				- 701
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort




# 2026-08-15

- TODO:
	- `must_lc_list.md` (doing)
		- DFS
		
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- Graph.md
	- `8.2) Finding Bridges (Critical Connections)`

- topology_sorting.md

- Heap.md


- stack.md


- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 514 (doing)
			- https://leetcode.com/contest/weekly-contest-514/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- graph
			- 743
			- 797
			- 787
			- topo sort
				- 210
			- Bipartite Graphs
				- 785
				- 886
				- 1042
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort


# 2026-08-14

- TODO:
	- `must_lc_list.md` (doing)
		- DFS
		
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- Graph.md

- Heap.md


- stack.md


- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-13

- TODO:
	- `must_lc_list.md` (doing)
		- Binary Search
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- Graph.md

- Heap.md


- stack.md


- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md
  - hash_map.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- hashmap
			- 525
			- 146
			- 438
			- 554
			- 1257
			- 1726
			- 2471
			- char replace
				- 424
			- min swap
				- 670
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-12

- TODO:
	- `must_lc_list.md` (doing)
		- Binary Search
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- hash_map.md
	- `2-10) LRU Cache — LC 146`


- stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- hashmap
			- 525
			- bi direction map
				- 205
				- 290
			- graph with hashmap
				- LC 133, LC 1257
			- treeMap
				- LC 729/731/732 - My Calendar seriess
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort


# 2026-08-11

- TODO:
	- `must_lc_list.md` (doing)
		- Recursion
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- graph.md
	- `Template Comparison Table`


- stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md
  - Difference Array.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- diff array
			- 1094
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-10

- TODO:
	- `must_lc_list.md` (doing)
		- Two Pointers
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `2) LC Example`

- Difference Array.md
	- `Template 1: Basic Difference Array`


- stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- 109
			- 95
			- 96
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-09

- TODO:
	- `must_lc_list.md` (doing)
		- Sort
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- BST.md
	- `Template 6: BST Construction`


- stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - graph.md
  - dfs.md
  - tree2.md
  - priority_queue.md
  - monotonic_stack.md
  - complexity_drills.html
  - String.md
  - bfs.md
  - sort.md
  - set.md
  - 2 pointer.md
  - hash_map.md
  - tree.md
  - union_find
  - BST.md
  - Queue.md
  - greedy.md
  - difference_array.md
  - Dijkstra.md

  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md
  - binary_tree.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110
			- 652
			- 742
			- 863
		- binary tree
			- 297
			- 536
			- 108
			- 117
			- 257
			- 298
			- tree DP
				- 337
		- bst
			- 1382
			- 669
			- 776
			- 1026
			- BST Lazy Traversal
				-	 173
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort


# 2026-08-08

- TODO:
	- `must_lc_list.md` (doing)
		- Sort
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- binary_tree.md


- stack.md

- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - graph.md
  - dfs.md
  - tree2.md
  - priority_queue.md
  - monotonic_stack.md
  - complexity_drills.html
  - String.md
  - bfs.md
  - sort.md
  - set.md
  - 2 pointer.md
  - hash_map.md
  - tree.md
  - union_find
  - BST.md
  - Queue.md
  - greedy.md
  - difference_array.md
  - Dijkstra.md

  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md
  - array.md

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
			- 670
			- 1567
			- 334
			- 41
			- 251
			- prefix sum
				- 1109
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110,652,742,863
		- bst
			- 1382
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort



# 2026-08-07

- TODO:
	- `must_lc_list.md` (doing)
		- String
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- array.md
	- `2-1) Queue Reconstruction by Height — LC 406`

- stack.md



- review `all recent updated cheatsheets`
	- git commit msg

- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - graph.md
  - dfs.md
  - tree2.md
  - priority_queue.md
  - monotonic_stack.md
  - complexity_drills.html
  - String.md
  - bfs.md
  - sort.md
  - set.md
  - 2 pointer.md
  - hash_map.md
  - tree.md
  - union_find
  - BST.md
  - Queue.md
  - greedy.md
  - difference_array.md
  - Dijkstra.md

  - (20260805 - )
  - heap.md
  - time_space_complexity.md
  - monotonic_stack.md
  - Collection.md

- `MUST LC problems`
	- todo

- Blind 75

	- math & geometry (doing)

- needcode 150

	- greedy
	- intervals
	- math & geometry

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- Array
			- 341
			- freq arr + running cnt
				- 2657
				- 349
				- 350
				- 442
			- Index Contribution Counting
				- 2063
				- 907
				- 2104
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
			- 907
			- 402
			- 2104
		- tree
			- 1110,652,742,863
		- bst
			- 1382
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort
		- `Combinations VS Permutations` in DP
			- https://github.com/yennanliu/CS_basics/blob/master/leetcode_python/Dynamic_Programming/coin_change_2.py#L125


# 2026-08-06

- TODO:
	- `must_lc_list.md` (doing)
		- Heap
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- monotonic_stack.md
	- `2-7) Sum of Subarray Minimums (LC 907) — Monotonic Stack`

- stack.md



- review `all recent updated cheatsheets`
	- git commit msg

- backtrack.md
	- todo: `2-5) Combinations — LC 77s`


- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - graph.md
  - dfs.md
  - tree2.md
  - priority_queue.md
  - monotonic_stack.md
  - complexity_drills.html
  - String.md
  - bfs.md
  - sort.md
  - set.md
  - 2 pointer.md
  - hash_map.md
  - tree.md
  - union_find
  - BST.md
  - Queue.md
  - greedy.md
  - difference_array.md
  - Dijkstra.md
  - heap.md
  - time_space_complexity.md

- `MUST LC problems`
	- todo

- Blind 75

	- math & geometry (doing)

- needcode 150

	- greedy
	- intervals
	- math & geometry

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
			- 84
			- 503
			- 456
			- 901
		- tree
			- 1110,652,742,863
		- bst
			- 1382
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort
		- `Combinations VS Permutations` in DP
			- https://github.com/yennanliu/CS_basics/blob/master/leetcode_python/Dynamic_Programming/coin_change_2.py#L125


# 2026-08-05

- TODO:
	- `must_lc_list.md` (doing)
		- Heap
		- remain: 97
			- daily: 97 / 10 ~ = 9
	- blind 75
	- neetcode 150
	- review all `cheatsheets`


- monotonic_stack.md
	- `Universal Template`

- stack.md



- review `all recent updated cheatsheets`
	- git commit msg

- backtrack.md
	- todo: `2-5) Combinations — LC 77s`


- python_trick.md
	- 2) LC Example


- dp.md
	- todo: `Template 7-1: One Edit Distance (LC 161) — Exactly-1-Edit Variant`


- OK:
  - graph.md
  - dfs.md
  - tree2.md
  - priority_queue.md
  - monotonic_stack.md
  - complexity_drills.html
  - String.md
  - bfs.md
  - sort.md
  - set.md
  - 2 pointer.md
  - hash_map.md
  - tree.md
  - union_find
  - BST.md
  - Queue.md
  - greedy.md
  - difference_array.md
  - Dijkstra.md
  - heap.md
  - time_space_complexity.md

- `MUST LC problems`
	- todo

- Blind 75

	- math & geometry (doing)

- needcode 150

	- greedy
	- intervals
	- math & geometry

- LC weekly
	- `data/lc_weekly/lc_weekly_gpt.md`
		- Weekly Contest 187 (doing)
			- https://leetcode.com/contest/biweekly-contest-187/
	- LC docs contest
		- https://leetcode.doocs.org/contest/

- Others
	- DP - `0/1 Knapsack and` -> revisit
	- recent updated cheatsheet
	- TODO LC:
		- 34(todo),875(todo),81(todo)
		- 377(todo, Permutations DP),210
		- 312
		- 416,494 (0/1 Knapsack)
			- 0/1 knapsack DP
		- 1143, 72
		- 663,508
		- 701,450
		- backtrack
			- 20
			- 22
			- 39
		- linked list
			- 92
		- tree
			- 1644
			- 1650
			- 1676
		- tree - distance
			- 1740
			- 863
			- 865/1123
		- tree -> graph
			- 863
		- mono stack
			- 853
		- tree
			- 1110,652,742,863
		- bst
			- 1382
		- Dijkstra
			- 1631
			- 1976
		- heap
			- 1353
			- 264
			- 1647
			- 2406
			- 621
		- interval
			- 729
			- 731
			- 732
			- 1024
		- trie
			- 1268
			- delete op
				- https://yennj12.js.org/CS_basics/cheatsheets/trie.html#template-6-trie-with-delete-operation
		- lazy_bst_in_order(todo),173(todo),2616(todo, compare PQ)
		- 2 pointers (similar to LC 31)
			- table with LC 31, 1053, 556, 60, 46, 47, 3348
		- topo_sort
		- `Combinations VS Permutations` in DP
			- https://github.com/yennanliu/CS_basics/blob/master/leetcode_python/Dynamic_Programming/coin_change_2.py#L125
