00:00:00
 November 2022. Taylor Swift's Eras Tour pre-sale opens on Ticketmaster. The site gets hit with 3 and 1/2 billion requests, four times its biggest peak ever. Pages freeze. Fans lose tickets that were already in their cart. Two days later, the public sale was canceled. You don't survive a day like that with clever code. You survive it with good design. And that matters more than ever. AI is writing more and more of our code. For a lot of us, most of it. But the code was never the hard part. The hard part is deciding how the

00:00:34
 pieces fit together so the app doesn't collapse when real traffic hits. That's system design, and it's quickly becoming the most valuable skill a developer can have. That's why in this series, we're learning the 100-plus most important system design concepts. Follow along with this video and the next ones, and you'll be able to design real-world applications, not just pass the interview, actually build the thing. Part one covers 20. The ones every popular road map agrees on. We're

00:01:03
 building a concert ticket app, and every time it breaks, we'll learn the concept that fixes it, how it works, and what it costs. We'll start from the very basics to senior engineer interview level concept. So, let's get started. Client-server architecture. Do you ever wonder how the web actually talks? Let's say we have built our ticket booking app, and you open it and tap a concert. But your phone doesn't have that concert stored anywhere. So, it asks for it. The request goes to a computer that's always

00:01:33
 on, always listening. That's the server, and your phone is the client. Client asks, server answers. Almost every app you use works like this. This two-way communication is the client-server architecture. Simple, right? But there's already a catch. Out of billions of computers online, how does your phone find the right one? That's why we need IP addresses and DNS. Every device online has an IP address, basically a phone number for computers, but nobody memorizes those. So, you type a name

00:02:06
 like yourtickets.com and DNS, the domain name system, looks up the number for you. If your phone doesn't know it yet, a DNS resolver asks down the chain from root servers, then the .com servers, then the server that knows yourtickets.com. The answer gets cached, so the next lookup is instant. DNS sounds boring until it breaks. In October 2025, a bug in Amazon's DNS automation wiped out the address of one of its core database services. The database was running fine, but nothing could find it. Apps like

00:02:40
 Snapchat and Fortnite were disrupted for hours. There's a reason engineers joke, it's always DNS. Back to our ticket app. DNS helps fans find our server using a name like yourtickets.com, but first, we need to register that domain. That's where today's sponsor, Porkbun, comes in. Are you still using GoDaddy or Namecheap? Check out Porkbun instead. The pricing is refreshingly honest. Most domains are sold at cost, and first-year and renewal prices are both listed upfront. Renewals stay as

00:03:13
 close as possible to the regular first-year price, so no nasty surprises next year. Every eligible domain comes with free Whois privacy to keep your personal info private and a free SSL certificate, which is what lets your site use HTTPS. You also get free URL and email forwarding, free hosting trials, and no pushy upsells at checkout. Need more than a domain? There's cloud hosting for WordPress, powered by WP Cloud from the people behind wordpress.com, with a free AI website builder included. Every domain

00:03:45
 gets 15 days of free email hosting, and ProtonMail starts at just $5.99 a month. Buying a domain takes minutes, and your domains, DNS, and SSL all live in one clean dashboard. If you get stuck in the process, you reach real humans 365 days a year. No chatbot loops. No wonder Forbes Advisor and USA Today both rank Porkbun the number one domain registrar with over 20,000 Trustpilot reviews averaging 4.8. Head to porkbun.com and use code Codish26 to get a dollar off your next domain. The link is in the

00:04:20
 description. Okay, back to our app. So, your phone has the server's number, aka IP address, but having a number doesn't mean you speak the same language. How does it actually ask for a concert? In that case, your phone and the server need a shared language. That language is HTTP or Hypertext Transfer Protocol. Every request has a method. Get fetches something. Post creates something. Put updates and delete removes. Plus headers, like who you are and sometimes a body with the data. Every response has

00:04:55
 a status code and the first digit tells you who's to blame. 200 means that it worked. 400s means the client messed up, like 404 not found. And 500 means there is a problem on the server side. But plain HTTP travels as readable text. Anyone on the same coffee shop Wi-Fi could read it and using the HTTPS, which is a secure version of HTTP, fixes that with TLS. The server proves who it is with a certificate. That SSL certificate from earlier. Then, both sides agree on a secret key and everything is

00:05:31
 encrypted. If you intercept it, all you get is noise. Now, they can talk safely. But HTTP only says how to ask, not what you can ask for. That's what an API is for. An application programming interface is a contract, like a menu. Order what's on it and you get exactly that back, usually as JSON. The most popular style is REST. Everything is a resource with its own address and the HTTP method is the verb. Get {slash} concerts lists the shows. Post {slash} orders buys a ticket. Notice it's

00:06:06
 {slash} orders, not {slash} create order. REST is also stateless. Each request carries the information needed to handle it, including a login token. The server doesn't need to remember earlier requests. Hold on to that. It'll help when we add more servers. But, our seat map is only a snapshot. Someone buys B12 a second later and your screen still shows it as available. You tap it. Sorry, seat taken. We need the server to tell our app when a seat sells without waiting for us to ask again. That's

00:06:38
 where WebSockets come in. You could ask the server every second, "Anything new? Anything new?" That's called polling. But, with a million fans doing it, that's a million requests every second, even when nothing changes. Your server is doing all that work just to say, "No updates." WebSockets fix this. Polling is like texting someone every second to ask for news. A WebSocket is like staying on a phone call. When something happens, you just hear it. Under the hood, it starts as a normal HTTP

00:07:09
 request, then upgrades into a two-way connection that stays open. Now, the server doesn't wait to be asked. The moment B12 sells, it pushes the update and the seat turns gray on every screen. But, there's a catch. Each fan is connected to just one server. If B12 sells on server A, fans on server B never hear about it. The fix is Pub/Sub, short for publish/subscribe. Every server subscribes to a shared channel, often in Redis. Server A publishes the sale once. Every server receives it and each one pushes it to

00:07:43
 its own fans. Servers can send notifications, too. When a payment succeeds, the payment provider sends an HTTP request to our server to confirm it. That's a webhook. We get notified instead of repeatedly checking. But, we still need a permanent record of who bought seat B12. If that information lives only in the server's memory, a restart wipes it out. We need somewhere to save our seats and orders that survive a restart. Now, all those seats, users, and orders need a permanent home. That's your database. One major choice

00:08:16
 is SQL or NoSQL. SQL databases like Postgres organize data into tables with defined schemas. They support ACID transactions. Every alphabet of ACID means the following. A for atomicity, C for consistency, I for isolation, and D for durability. Atomicity means related changes all succeed or all roll back. Consistency means the database enforces the rules you define. Isolation controls how simultaneous transactions interact. And lastly, durability means committed changes survive a crash. NoSQL is a

00:08:54
 family of databases or document stores like MongoDB, key-value stores like DynamoDB, and wide column stores like Cassandra. They offer different data models and scaling options with different tradeoffs in queries and transactions. Here's the thing. An app can use both types of database. SQL for orders and payments, a key-value store for sessions. Choose based on your data, how you access it, and the guarantees you need. Okay, our app now saves purchases reliably. Then, a friend tries it and says, "It feels slow." But, are

00:09:28
 individual requests taking too long or are too many requests arriving at once? To understand why it feels slow, we need two measurements, latency and throughput. Picture a coffee shop. Latency is how long you wait for your coffee. Throughput is how many coffees the shop makes per hour. A busy shop can serve hundreds of customers and still keep each one waiting. In our app, latency is how long one request takes. Throughput is how many requests we complete per second. Handling lots of requests doesn't necessarily mean

00:10:00
 answering them quickly, and averages can hide the worst delays. Engineers also track P99, the time within which 99% of requests finish. If that's 2 seconds, roughly one in 100 requests takes even longer. Now, [clears throat] imagine our server can process 500 requests per second, but 10,000 arrive in a single second. Requests pile up, and waiting times climb. We check the metrics. The database has room, but the application server CPU is maxed out. So, we found the bottleneck. Now, we need more

00:10:35
 computing power. But, should we upgrade this machine or add more machines? This is where the level two of system design starts, where we will make the system faster and more scalable. In the previous concept, we found the bottleneck where our CPU got maxed out by many concurrent requests. Now, we can scale in two directions. The first way is vertical scaling. Vertical scaling means upgrading one machine with more CPU or memory. It's often the simplest option with few application changes. But, hardware has limits. Upgrades get

00:11:07
 expensive, and we're still depending on one server. If it fails, the app goes down. The second one is horizontal scaling, where we add more machines and share their work. If one fails, the others can keep serving users, provided they have enough capacity. Cloud auto scaling can add servers as demand grows, and remove them when traffic drops. But, starting new servers takes time. Remember our stateless requests? This is where they help. Each request carries its own context, so any application

00:11:38
 server with access to the shared data can handle it. But now we have five servers, while users still connect through one address. We need something to distribute those requests and stop sending traffic to a server when it fails. That's the load balancer's job. Load balancers sit in front of our servers and distribute incoming traffic. It might use round robin, 1 2 3, then back to 1, or choose the server with the fewest active connections. It can also use the client's IP address to choose a

00:12:08
 server consistently. Load balancer also runs regular health checks. If a server stops responding, the load balancer sends new requests to healthy ones. Requests already in progress may still fail, but one broken server doesn't have to take down the whole app. Many load balancers also act as reverse proxies, where they receive requests on behalf of the servers behind them. That layer can handle jobs like HTTPS termination, too. Now, traffic is spread across healthy servers, but a user opens my tickets and

00:12:39
 it still takes 4 seconds. We trace the request. The application server responds quickly, but the database scans millions of orders to find that fan's purchases. We've distributed the traffic. Now, we need a faster way to find the data. That's what an index provides. Think of the index at the back of a textbook. Find the topic, jump to the page. A database index works similarly. It often uses a B-tree, a sorted structure that narrows the search at each step. So, even 100 million rows take just a

00:13:10
 handful of steps. Without a suitable index, finding orders by email may require scanning the entire table. With one, the database can quickly locate the matching records. You can also index multiple columns together. For my tickets, we might index email first, then order date. That groups each user's orders together and helps retrieve their newest purchases first. Here is the thing. Indexes take storage and changes to the data require maintaining the affected indexes. So, build them around the queries your app actually runs. At

00:13:43
 this point, our lookups are faster. Then, a million fans open the same concert page. We're still asking the database for the same details a million times. Why repeat the work when we could reuse the answer? That's what caching does. Save an answer so we can reuse it. A cache keeps frequently requested data somewhere fast, often in memory, using a tool like Redis. A common pattern is cache-aside. Check the cache first. If the data is there, return it. Otherwise, read the database, save a copy in the

00:14:13
 cache, and return the result. The next request can use that copy. But, copies can become outdated. Change the showtime and the cache may still return the old one. A TTL, or time to live, makes an entry expire after a set period, like 60 seconds. For changes that can't wait, we can remove or update the cached entry directly. Expiration can create another problem, like cache stampede, where a popular entry expires and thousands of requests hit the database together. One solution is to let a single request

00:14:45
 refresh it while the others wait. Now, our database does less work. But, a user in Sydney still waits for posters and scripts to arrive from Virginia. A cache sitting beside our server doesn't shorten that journey. We need copies closer to the users. That's where a CDN, or content delivery network, comes in. Think of it as regional warehouses for your app's files. CDN helps you to keep copies near the people who need them. Let's say our ticket app loads a 2-MB JavaScript file. Every fan downloads the

00:15:16
 same file. Instead of sending it from our main server every time, a nearby CDN server, called an edge server, can deliver a cached copy. If that edge server doesn't have the file, it fetches it from our origin, stores a copy, and serves later requests locally. The origin could be our server or object storage, like Amazon S3. That means shorter journeys for downloads and less traffic reaching our origin. But, a user's order history still needs a database lookup. As purchases grow, one database handles more and more reads.

00:15:49
 And if that machine fails, checkout stops entirely. We need more read capacity and another database ready to take over. Replication gives us both by keeping copies of the database on other machines. In a common setup, one primary handles rights, while replicas receive those changes and serve reads. If the primary fails, a replica can take over. That's a failover, and it needs coordination so two machines don't both act as primary. The copies can stay updated in two ways. With synchronous

00:16:21
 replication, the primary waits for a replica to acknowledge a write before reporting success. That improves durability, but adds waiting time. With asynchronous replication, the primary can report success before replicas catch up. That reduces waiting, but a failure can lose changes that haven't reached a replica yet. That delay also affects what users see. A fan buys a ticket, opens my tickets, and finds nothing. The replica hasn't received the order. One practical fix is to read from the

00:16:51
 primary immediately after a purchase. Now, we've spread the reads across several machines, but every new order still goes through one primary, and every replica stores the same growing data set. Eventually, that primary runs out of write capacity or storage. Adding another complete copy won't solve either problem. Instead of making another copy, we divide the data. That's sharding. Several databases, each responsible for a different slice and its rights. One approach is range-based sharding. For

00:17:22
 order histories, one shard might hold the first million user IDs, another the next million. It's simple, but some ranges may be much busier than others. Another approach hashes the user ID to choose a shard. This tends to spread records more evenly, though evenly distributed data doesn't guarantee evenly distributed traffic. That's why the shard key matters. Put each concert on one shard, and a superstar's show can overwhelm its database, while smaller events leave theirs almost idle. That's

00:17:54
 a hot shard. Sharding also makes queries and transactions across shards more complicated. Teams sometimes copy details, like the concert name, into each order to avoid extra lookups. Adding shards can require moving data, too. Consistent hashing helps reduce that movement. Each shard can also have replicas in different locations. Now, imagine the connection between Virginia and San Francisco breaks. Both locations are running, but they can't exchange updates. A fan wants B12, and the San Francisco server can't confirm whether

00:18:26
 Virginia already sold it. What should happen to that purchase? CAP theorem. That broken connection is a network partition. San Francisco now has a choice: refuse or delay a purchase it can't safely verify, protecting consistency, or accept the purchase using its local information, preserving availability, but risking a conflicting sale. That's the problem behind CAP: consistency, availability, and partition tolerance. You'll often hear "pick two." More precisely, during a partition, you

00:19:00
 can't guarantee both a consistent view of the data and a valid response from every working node. For seats, we protect consistency, even if checkout has to wait. For a view counter, we might keep accepting updates and tolerate temporary differences, but those differences don't fix themselves. With eventual consistency, updates spread and conflict resolution rules reconcile them. Once communication recovers and new updates stop, the copies converge. Eventually describes that guarantee, not a fixed deadline.

00:19:32
 Strong consistency gives reads the latest completed write. Maintaining that guarantee can require extra coordination and make some operations unavailable during a partition. We've made decisions about how our data handles failure. Now a different bottleneck appears. 50 engineers share one code base and one deployment. The payments team is ready to release, but it has to wait for an unrelated search change. Our next problem is letting teams work independently. Microservices separate those responsibilities into services

00:20:03
 that can deploy and scale independently. Each service controls its own data. On sale day, we might run 20 checkout instances, but only two for user profiles. That independence comes with a cost. Function calls become network calls that can fail or timeout. Debugging one purchase may mean following requests across five services. Changes involving several services also become harder to coordinate. And as machines start and stop, services need to locate one another. Service discovery tracks where they're running, often

00:20:36
 through internal DNS. Microservices make sense when independent teams and workloads justifies that complexity. A growing user count alone doesn't mean we should split the app. Now we've created another problem. How does the mobile app reach all these services? It shouldn't need to track 20 addresses, and we don't want shared checks like authentication and request limits implemented differently at every entrance. So, you give it one front door called an API gateway. An API gateway gives the app

00:21:07
 one address to use. The app sends its requests there, and the gateway forwards them. Orders to the order service, payments to the payment service. The app only knows one address. It can also handle shared tasks, like checking logins and recording requests. And it can gather information from several services. The concert screen asks once, and the gateway brings back the event, venue, and artist details together. The services still do the actual work, like reserving seats and charging cards. We can also run more than one gateway, so

00:21:40
 losing one doesn't block the whole app. Now, users have a simple way in, but bots can use that same entrance, too. One bot sending thousands of requests can consume the capacity real users need, even if every request has a valid login. Remember the Eras Tour? Ticketmaster blamed a big part of that traffic on bots, and bots never get tired. Rate limiting protects that capacity by controlling how many requests each user can send. Exceed the limit, and the server returns 429, which means too many requests. One approach

00:22:14
 allows 100 requests per minute, but there's a catch. Someone could send 100 just before the minute ends, then another 100 as the next minute starts. That's 200 requests almost at once. A token bucket gives us more control. Each user gets a limited number of tokens. Every request spends one, and tokens refill at a steady rate. A few quick requests are fine. Keep sending them too fast, and the tokens run out. With several servers, we can track those tokens in a shared store, like Redis. Switching servers won't give the user a

00:22:47
 fresh allowance. Now, one aggressive client has less room to overwhelm the app. But a real fan taps buy and still waits several seconds. The purchase has succeeded. Check out is just waiting for the confirmation email and other follow-up work to finish. Once the purchase is confirmed, the fan shouldn't have to wait for an email. A message queue lets us move that follow-up work into the background. Check out Handle's what can't wait. Reserve the seat, charge the card, and save the confirmed

00:23:15
 order. It also reliably records the follow-up jobs, so workers can pick them up from a queue. Those workers generate the ticket, send the email, and update analytics. If the email service is down, its job can wait and retry. If orders arrive in a burst, the queue holds the extra work while workers catch up. Jobs that repeatedly fail can move to a separate queue for investigation. Checkout can now respond without waiting for every task to finish. But retries create another problem. A worker might

00:23:45
 finish a job then crash before telling the queue it's done. The queue sends that job again. The same thing can happen with payments. The charge succeeds, but the response gets lost. So, the app retries. We need a way to repeat the request without repeating the charge, which brings us to the last concept of this video. That's item potency. Repeating an operation has the same effect as doing it once. Setting your email to the same address twice changes nothing the second time. Adding $50 to a balance twice adds $100. That's

00:24:18
 the difference. For payments, we give each purchase a unique ID called an item potency key. The app keeps that same key whenever it retries the same purchase. The server records the key and tracks the payment. Once it finishes, it saves the result. If another request arrives with that key, the server returns the saved result instead of charging again. If two requests arrive together, the database allows only one to claim the key. The other checks the existing payment instead of starting another. We

00:24:48
 also reuse a key when calling the payment provider. That protects us if the charge succeeds, but our server crashes before saving the result. Now, return to our fan. They tap pay, the charge succeeds, and the response disappears. The app retries with the same key and recovers the original result. Two attempts, but one charge. So, we have come to the end of the video. Let's replay the whole thing. They open the app, DNS finds the address, HTTPS protects the connection, cached concert details load quickly, and

00:25:20
 a nearby CDN server delivers the poster. They tap buy. The gateway checks their login. Rate limits help protect capacity, and a load balancer chooses a healthy server. The database reserves the seat for one buyer. Workers handle the ticket and email in the background. Then, the connection drops. The app retries with the same item potency key. Every part solved a specific problem, and every solution had a cost. That's system design. Understanding what your app needs, choosing what helps, and

00:25:52
 knowing the tradeoffs. Sure, AI can help write the code. You still need to understand the decisions behind it. 20 concepts down, 80 plus to go. In part two, we'll explore consistent hashing, circuit breakers, and more ways to keep real applications running. Subscribe so you don't miss it. Now, put what you've learned into a project of your own. When you're ready to share it, start with a domain from Porkbun. Transparent pricing, low renewal rates, free whois privacy, and free SSL certificate on

00:26:21
 eligible domains. Use code codus26 at porkbun.com for $1 off your next domain. The link is in the description. See you in part two.

