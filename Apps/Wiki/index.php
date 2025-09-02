<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Web Page</title>
    <style>
        body {
            font-family: "Arial Black", Arial, sans-serif;
            text-align: center;
            margin: 50px;
            background: url('images/photo.jpg') no-repeat center center fixed;
            background-size: cover;
            color: #333;
        }
        header {
            background: linear-gradient(90deg, rgb(100, 0, 75), #0097a7);
            color: #fff;
            padding: 5px 0;
            font-size: 1em;
        }
        section {
            font-family: "Arial Black", 'Times New Roman', Times;
            margin: 100px auto;
            padding: 100px;
            background: rgba(223, 222, 234, 0.8); /* Semi-transparent background */
            border-radius: 50px;
            box-shadow: 0px 4px 20px rgba(75, 3, 208, 0.2);
            max-width: 200px;
            font-size: 1em;
            width: 50%;
            text-align: match-parent;
        }
        footer {
            margin-top: 10px;
            padding: 50px;
            background:rgb(77, 0, 0);
            color: #fff;
            font-weight: bold;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap-reverse;
            font-size: 1em;
        }
        .footer-left {
            text-align: left;
            flex: 1;
        }
        .footer-right {
            
            text-align: right;
            flex: 2;

        }
        footer a {
            color:rgb(53, 167, 0); /* Set the name color to a blue shade */
            font-weight: normal;
            transition: color 0.2s ease; /* Smooth transition for hover effect */
        }
        footer a:hover {
            color: #ff5722; /* Change color to orange when hovered */
        }
    </style>
</head>
<body>
    <header>
        <h1>Welcome from My Golden Country ❤️</h1>
    </header>
    <section>
        <h2>MYANMAR</h2>
        <p><a href="https://en.wikipedia.org/wiki/Myanmar" target="_blank">History</a></p>
        <p><a href="https://my.wikipedia.org/wiki/%E1%80%A1%E1%80%94%E1%80%B1%E1%80%AC%E1%80%BA%E1%80%9B%E1%80%91%E1%80%AC" target="_blank">အနော်ရထာ</a></p>
        <p><a href="https://my.wikipedia.org/wiki/%E1%80%98%E1%80%AF%E1%80%9B%E1%80%84%E1%80%B7%E1%80%BA%E1%80%94%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA" target="_blank">ဘုရင့်နောင်</a></p>
        <p><a href="https://my.wikipedia.org/wiki/%E1%80%A1%E1%80%9C%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%B8%E1%80%99%E1%80%84%E1%80%BA%E1%80%B8%E1%80%90%E1%80%9B%E1%80%AC%E1%80%B8" target="_blank">အလောင်းမင်းတရား</a></p>
    </section>
    <footer>
        <div class="footer-left">&copy; 2025 My Web Page. All rights reserved.</div>
        <div class="footer-right">
            Designed by <a href="https://scholar.google.com/citations?hl=en&user=IoyWIW8AAAAJ&view_op=list_works&gmla=AOv-ny9vNCYacop3hN76RpZVjrUxiwKuk_PQzn5LuyOQkGRaNrykOfRyXMR8etHncPDoI_NzOgLiWkN9MXcCK25p" target="_blank">Min Thu Khaing</a>
        </div>
    </footer>
</body>
</html>
