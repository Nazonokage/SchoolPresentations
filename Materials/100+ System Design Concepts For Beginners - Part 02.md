00:00:00
 In part one, I have covered the foundations, like HTTP, databases, and caching. Today, it's 20 more concepts connected into one story. Let's start where every request starts, getting bytes from a phone to your server. Your phone sends data in small packets, and the internet makes no promises. Packets may get lost, duplicated, or arrive out of order. So, who fixes that? Usually TCP, the Transmission Control Protocol. TCP usually starts with a quick handshake. Your phone says hello, the server says hello back, and your phone

00:00:31
 confirms it. Every packet is numbered, and anything missing is resent, like tracked mail. But safety costs time. The handshake adds a round trip before any data moves. And if one packet goes missing, everything behind it waits. That's called head-of-line blocking. Now picture a video call. If one frame is lost, should the call freeze while it's resent? No, just skip it. That's UDP, the User Datagram Protocol. No handshake or waiting. Video calls, games, and DNS lookups use it because for live stuff,

00:01:01
 late data is useless. Then there's QUIC, pronounced quick. It runs on UDP but adds reliability and encryption back. It connects faster, a lost packet only stalls its own stream, and it survives switching from Wi-Fi to mobile data. It powers HTTP/3. But in a real system, the first machine your packets hit usually isn't your server. It's a proxy, which is a middleman passing requests along for someone else. The question is, who's it working for? A forward proxy works for the user. Your office might route

00:01:32
 all traffic through one to block certain sites. The website sees the proxy, not you. A reverse proxy works for the server. Users talk to it, and it decides which of your servers handles each request, so your real servers stay hidden. It can also handle HTTPS and cache popular responses. Nginx is a common example. The load balancer, CDN, and API gateway from part one are all reverse proxies, each with a speciality. Forward proxy hides the client. Reverse proxy hides the But now your reverse proxy is the front

00:02:03
 door to your whole app, and front doors attract trouble. You just launched your app. Traffic jumps a hundredfold in a minute, but it's not real users. It's a botnet. Thousands of hacked devices hitting you at once until real users can't get in. That's a DDoS, a distributed denial of service attack. It comes in three flavors. Some attacks just flood your bandwidth. Some abuse that TCP handshake, opening thousands of connections and never finishing them. And the sneakiest send normal-looking

00:02:32
 requests to your most expensive pages, like search. Now, the defense for that starts at the edge, where networks like Cloudflare absorb the flood across hundreds of servers. Rate limiting from part one handles the rest. Then there's the opposite threat, one poisoned request, like malicious code typed into your search box. That's called SQL injection. WAF, a web application firewall, inspects every request to block attacks like it. DDoS protection stops the flood. A WAF stops the poison.

00:03:02
 You need both. But first, every app online starts with a domain. >> That's where today's sponsor, Porkbun, comes in. Are you still using GoDaddy or Namecheap? Check out Porkbun instead. The pricing is refreshingly honest. Most domains are sold at cost, and first-year and renewal prices are both listed upfront. Renewals stay as close as possible to the regular first-year price, so no nasty surprises next year. Every eligible domain comes with free whois privacy to keep your personal info

00:03:32
 private and a free SSL certificate, which is what lets your site use HTTPS. You also get free URL and email forwarding, free hosting trials, and no pushy upsells at checkout. Need more than a domain? There's cloud hosting for WordPress powered by WP Cloud from the people behind wordpress.com with a free AI website builder included. Every domain gets 15 days of free email hosting, and Proton Mail starts at just $5.99 a month. Buying a domain takes minutes, and your domains, DNS, and SSL all live in one clean dashboard. If you

00:04:08
 get stuck in the process, you reach real humans 365 days a year. No chatbot loops. No wonder Forbes Advisor and USA Today both rank Porkbun the number one domain registrar with over 20,000 Trustpilot reviews averaging 4.8. Head to porkbun.com and use code codis26 to get a dollar off your next domain. The link is in the description. >> Okay, back to it. The front door is solid. Now let's make your app feel alive. Someone likes your photo. You expect that notification instantly, but HTTP

00:04:42
 works on request and response. Your phone asks and the server answers, but the server can't speak for itself first. The simple workaround is polling where you ask every few seconds, anything new? Usually the answer is no. That's wasted requests and late updates. Long polling is smarter. The app asks once and the server holds the request open until something happens, then answers. The app immediately asks again. It feels real time, but every waiting user holds a connection open. For notifications,

00:05:11
 server sent events or SSE is even better. The app opens one connection and the server keeps streaming updates down it. It's one way, and if it drops, the browser reconnects by itself. Many AI chat apps stream their answers this way. For two-way talk like chat or games, there's WebSockets from part one. Now, how does your app ask for data without wasting it? With a typical REST API, the app calls one endpoint for the user, one for their posts, and one for their followers. That's three round trips, each returning

00:05:41
 more data than the screen needs. GraphQL fixes this with a single endpoint. Your app sends one query describing exactly what it wants and gets back exactly that. Nothing more, nothing less. Behind it is a schema, a contract that says what data exists and what type it is. That gives developers autocomplete and catches mistakes early. But if you ask for 100 posts and their authors, a naive server makes 100 separate database calls. That's the N + 1 problem, and batching fixes it. GraphQL doesn't

00:06:10
 remove complexity. It moves it from the app to the server. But inside your backend, a very different conversation is happening. By now, your backend has split into microservices. Users, posts, payments, all talking thousands of times a second. JSON text for every call adds up. It's bulky, slow to parse, and unchecked. Enter gRPC, Google's framework for remote procedure calls. In plain English, one service calls a function on another as if it were local. You describe your data once using protocol

00:06:41
 buffers, and gRPC generates code for both sides in almost any language. Data travels as compact binary, far smaller and faster than JSON. And numbered fields let old and new versions still understand each other. It runs on HTTP 2, so many calls share one connection, and it can stream data both ways. The downside is that binary is hard to read when you're debugging, and browsers can't speak gRPC directly. So the usual pattern is REST or GraphQL for the outside world and gRPC inside. Now your

00:07:10
 feed hits a wall. Your biggest creator has a million posts. You can't send them all at once. So you split them into pages. The obvious way is offset pagination. Page one is the first 20 posts. Page 50 skips 980 and gives you the next 20. Simple, and you can jump anywhere. But there are two hidden problems. To skip 980 rows, the database still reads all 980 and throws them away. So deep pages crawl. And if new posts arrive while you scroll, everything shifts. You see a post twice or miss one. It's like

00:07:42
 finding your place in a book by counting from page one every time. On the other hand, cursor pagination uses a bookmark instead. Each page comes with a cursor that remembers the last post you saw, like its timestamp and ID. The next request asks for 20 after that, and an index jumps straight there. Page 1,000 is as fast as page one, and new posts don't break anything. So far, we've only read data. Writing it is where things get dangerous. Let's say your app lets users tip creators, like YouTube. A user sends

00:08:11
 $10. Your code subtracts it from the user, then adds it to the creator. Now the server crashes between those two steps. The user lost $10 and the creator got nothing. The money vanished. That's why databases have transactions, steps bundled together so they succeed or fail as one. Good transactions follow four rules called ACID. Atomicity means all or nothing. If anything fails, everything rolls back. Consistency means your rules always hold, like a balance can't go negative. Isolation means two

00:08:42
 transactions running at once can't see each other's half-finished work. And durability means once the database says done, the change survives a crash because it's logged to disk first. Your writes are safe. But is your data organized well? For example, a creator changes their display name. Simple, right? Not if that name was copied into every post, comment, and tip, 10,000 places. If you miss one place, the creator has two names, which would be very problematic. The fix is normalization. Store each

00:09:13
 fact once and point to it. The name lives in one row, posts point to it by ID, and one change updates everywhere. The formal rules called normal forms boil down to this. Data should depend on the key, the whole key, and nothing but the key. Here's the thing. To show a feed, the database must join posts, creators, and likes. And on huge tables, joins get expensive. So sometimes you go backwards on purpose. Denormalization copies data to speed up reads, like storing the light count right on the

00:09:42
 post instead of counting every time. Rule of thumb, normalize first and denormalize only where reads are slow and you've measured it. Even so, your feed hits the database millions of times a day. There's a much faster place to read from. Memory. You put a cache like Redis in front of the database. The most common pattern is cache aside or lazy loading. When your app needs a post, it checks the cache first. If it finds it there, that's a cache hit and it's fast. If not, it's a

00:10:10
 miss and then the app reads the database, saves a copy in the cache with an expiry time and returns it. It's called lazy because nothing is cached until someone asks. When a post is edited, the app updates the database then deletes the cached copy so the next read loads fresh data. Deleting beats updating because two racing updates can leave the old version behind. Only popular data takes up memory and if the cache crashes, you lose speed, not data. But first requests are slow and cache data can be slightly stale. If a hugely

00:10:40
 popular post expires, thousands of requests hit the database at once. The fix is that one request reloads it while the rest wait. Now, text has been handled, but what about a 2 GB video? Videos or big files usually go into object storage like Amazon S3. Think of an endless bucket where each file gets a unique key read or written with simple web requests. It's cheap, it scales almost without limit and it almost never loses data. Your database just stores the key. But how does a user upload straight to storage skipping your

00:11:12
 servers? That's the work usually handled by a pre-signed URL. Your server checks the user is allowed then creates a special signed link. It's like a guest pass that opens one door for 15 minutes. The phone uploads directly so your servers never touch the video. Once it lands, storage can trigger work like making a thumbnail. Just keep those links short-lived since anyone holding one can use it. But wait, checks the user is allowed? Who is the user and what may they do? Those are two different questions and mixing them up

00:11:41
 causes real security bugs. Authentication asks, who are you? You prove it with a password, a code on your phone, a fingerprint, or a passkey. Authorization asks, now that I know you, what can you do? That check happens on every request. Think of a hotel. The front desk checks your ID. That's authentication. Your key card opens only your room. That's authorization. Now, you're logged in. But how does the server remember you on the next request? HTTP has no memory. Every request arrives as a total stranger. So after

00:12:15
 login, your browser gets a cookie, which it sends back with every request to that site. The cookie isn't the login. It's the envelope carrying the proof. Mark it HTTP only so scripts on the page can't steal it. Now, what does go inside the request? First, sessions. The server saves a session record, say in Redis, puts a random ID in the cookie and looks it up on every request. Logging out is instant. Just delete the record. But every request needs a lookup and every server needs that store. JWT or JSON Web

00:12:45
 Token does that job. JWT carries the information itself, who you are, your role, and when it expires. It's signed so any server can verify it without looking anything up. Now, what happens when you tap login with Google? Years ago, some apps asked for your actual email password just to import your contacts. That's full access forever. OAuth 2.0 fixes that. Instead of your password, the app gets a limited permission you can take back. First, your app sends the user to Google asking for something specific like read

00:13:17
 contacts. The user logs in with Google and approves. Google sends back a short-lived code which your app trades for an access token. Now, it can read contacts and nothing else until the user revokes it. Mobile and single-page apps add a required safety step, PKCE, proving they started the login. So a stolen code is useless. But notice, OAuth is about permission, not identity. So Open ID Connect sits on top giving your app an ID token, a JWT that says who the user is, their ID, email, and name. That's what login with Google

00:13:48
 really is. Now, you add more servers behind your load balancer. Suddenly, users get logged out at random. Your session lives in one server's memory. When your next request lands on a different server, that server has never heard of you. That's a stateful service. It keeps user data in its own memory. It's fine with one server and painful with many. You can pin each user to one server with sticky sessions, but if that server dies, everyone on it is logged out. The fix is stateless servers, which remember nothing between

00:14:17
 requests. Either the request carries what's needed, like that JWT wristband, or the state lives in a shared store, like Redis or the database. Now any server can handle any request. Add them, remove them, lose them, nobody notices. But now you need lots of identical servers, fast. That's harder than it sounds. Every developer has heard it, but it works on my machine. Containers fix that. A container packages your app with everything it needs, code, libraries, runtime. Build it once and it runs the same everywhere.

00:14:49
 Docker made this popular. A virtual machine carries a whole operating system and boots slowly. A container shares the host system, so it starts in seconds. But now you've got hundreds of containers on dozens of machines. Who decides where each one runs, restarts the ones that crash, and rolls out new versions without downtime? That's where Kubernetes comes into the picture. You tell it what you want, like three copies of version two, and it works non-stop to make that true. If a container crashes,

00:15:15
 it starts a new one. If a machine dies mid-task, it moves the work. Three words you need to know before we move to the next concept. A pod is the smallest unit, usually one container. A deployment manages your copies and updates, and a service gives a changing group of pods one stable name. It's powerful but complex, so many teams use a managed version from their cloud provider. But how many copies should you ask for? Your traffic isn't flat. It's quiet at 4:00 a.m., busy at 9:00 p.m., and wild

00:15:44
 when a creator goes viral. Run enough servers for the peak all day and you pay for idle machines. Run too few and you crash at the worst moment. Auto-scaling needs a signal. Something has to tell the system when to add more servers. There are four common signals. The first is CPU. For example, when your servers are using more than 70% of their CPU, the system adds one more server. The second is traffic. That means how many requests arrive every second. The third is a queue. When jobs start piling up

00:16:12
 and waiting, you need more workers to handle them. The fourth is a schedule. If you know the rush comes every evening, you add servers before it starts, not after. Servers now start and stop all day long, and their addresses keep changing. Services still need a reliable way to find each other, and that's what we'll look at next. You used to write a server's IP address into a config file. With auto scaling, that address might be gone in an hour. The fix is service discovery. It's like

00:16:39
 your phone's contacts app. You don't memorize numbers, you look up names. At its heart is a service registry, a live list of healthy servers for every service. New servers register themselves, keep checking in, and get removed when they stop. Some callers check the registry and pick a server themselves, as Netflix famously did. Others call one stable address, like a load balancer that looks it up for them. On Kubernetes, it's built in. Every service gets a simple name, like payments, and requests are routed to

00:17:06
 healthy pods behind it. Just run several copies of the registry. If it goes down, nobody can find anybody. That's a lot of servers to manage. What if you didn't need to manage any of this? That's where serverless and edge functions come into the picture. Your app makes a thumbnail for every upload. That code runs for about a second. So why keep a server waiting all day for a task that takes a few seconds? With serverless, you don't. You upload just the function. The cloud provider runs it when something happens,

00:17:33
 scales it from zero to thousands of copies, and bills you only while it runs. A WS Lambda is the classic example. There are still servers, you just never see them. Functions are triggered by events, a web request, a new file in storage, a queue message, or a timer. Their cousins, edge functions, run small bits of code in data centers near your users, like Cloudflare workers. The first call after a quiet spell can be slow, called a cold start. Functions can't rely on memory between runs, and under steady, heavy traffic,

00:18:02
 they can cost more than servers. Spiky traffic or small jobs, serverless. Constant heavy load, containers. Notice that all these functions react to events, a video uploaded, a post liked, a tip sent. So where do all those events go? One upload needs to trigger five things, A thumbnail, follower notifications, search, analytics, and recommendations. If the upload service calls all five directly, one slow service slows everything down, and adding a sixth means changing the upload code. A message queue from part one helps, but

00:18:35
 it usually deletes each message once it's handled. What if five teams need the same event? That's event streaming, and the best known tool is Kafka. Kafka stores events in a log, like a tape that only grows. Reading doesn't delete anything. Events stay for days or longer. Each reader keeps its own bookmark called an offset. So notifications and analytics read the same events at their own pace, and anyone can rewind. For millions of events a second, each topic, like uploads, is split into partitions across

00:19:04
 many machines. Events with the same key, like one user, land in the same partition, so they stay in order. Workers share the partitions, so you scale by adding workers, and partitions are copied across machines, so one failure loses nothing. Okay, that brings us to the end of the video. Now put what you've learned into a project of your own. When you're ready to share it, start with a domain from Porkbun. Transparent pricing, low renewal rates, free whois privacy, and free SSL certificate on eligible domains. Use

00:19:33
 code codis26 at porkbun.com for $1 off your next domain. The link is in the description.

