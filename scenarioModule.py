import random

categories = {
    "Social Media": [
        {
            "id": "socmed1",
            "message": """@Shoopee_promo tagged you in a comment:
            🎉 Congratulations! You've been chosen as our lucky winner of ₱5,000 cash! Click this link 👉 bit.ly/shopeeprize2025 to claim your reward!""",
            "question": "Is this a safe way to claim a prize? What will you do?",
            "options": [
                "Click the link to claim the reward.",
                "Ignore and report the comment."
            ],
            "correct": 1,
            "explanation": """Scammers use fake promo pages to steal login or payment details. Official stores announce winners only on verified accounts."""
        },
        {
            "id": "socmed2",
            "message": """A friend shares a link on Messenger saying:
            OMG! Is this you in this video? 😂😂 bit.ly/video-clip23""",
            "question": "What will you do?",
            "options": [
                "Click the link to see the video.",
                "Confirm with your friend first before clicking."
            ],
            "correct": 1,
            "explanation": """Hackers use infected links that appear to come from friends. 
            Always verify before clicking suspicious links."""
        },
        {
            "id": "socmed3",
            "message": """You see a Facebook ad offering:
            Blue check verification for only ₱199 — Limited Slots!""",
            "question": "Should you trust this offer? What will you do?",
            "options": [
                "Report the ad as a scam.",  
                "Pay to get verified faster."
            ],
            "correct": 0,
            "explanation": """Verification can only be applied for directly through Meta or official platform settings. 
            Third-party offers are scams."""
        },
        {
            "id": "socmed4",
            "message": """An influencer posts a story:
            Free concert tickets giveaway! 
            Just log in with your Facebook account here 👉 concertfreepass.live""",
            "question": "Is this a safe way to join the giveaway?",
            "options": [
                "Ignore the post.",  
                "Log in to enter."
            ],
            "correct": 0,
            "explanation": """Fake login pages collect your credentials. Legit giveaways don't require logging in through external links."""
        },
        {
            "id": "socmed5",
            "message": """A message pops up from a verified-looking account:
            Instagram Security: Your account will be suspended in 24 hours. 
            Please verify now 👉 instagramsupport-page.com.""",
            "question": "What should you do?",
            "options": [
                "Follow the link to verify.",
                "Check for official notifications in the Instagram app.",  
            ],
            "correct": 0,
            "explanation": """This is a phishing scam impersonating a recruiter to steal personal data. Legitimate job offers come from verified company profiles and never ask for info via unknown links."""
        }
    ],

    "Email": [
        {
            "id": "email1",
            "message": """Subject: Class Schedule and Activities
            From: registrar@icct.edu.ph

            Good day, students!
            Next week's class schedule has been finalized. Please see the attached Class_Schedule_NextWeek.pdf and check the portal for upcoming activities.
            
            - ICCT Registrar's Office""",
            "question": "What should you do after receiving this email?",
            "options": [
                "Open and read it. It contains important class information.",
                "Block the sender. The attachment is suspicious."
            ],
            "correct": 0,
            "explanation": """This email is trustworthy because it comes from a verified and official school email address. Also, it only contains academic information and has no harmful attachments or links, making it completely safe to open and read."""
        },
        {
            "id": "email2",
            "message": """Subject: Delivery Attempt Failed — Pick Up Now
            From: notifications@parcelservice.com
            
            Your parcel could not be delivered. Click here to reschedule pickup and pay a small fee: http://delivery-track.order/claim""",
            "question": "How should you respond to this email?",
            "options": [
                "Follow the link and pay the fee.",
                "Ignore it and check the tracking directly on the official carrier's website."
            ],
            "correct": 1,
            "explanation": """This message appears suspicious because it comes from an unknown sender and requests payment via an external link."""
        },
        {
            "id": "email3",
            "message": """Subject: URGENT: Password Expiration
            From: it-services@univ-alerts.com
            
            Dear Student, 
            Your university account will be disabled in 24 hours due to password expiration. Click the link below to reset immediately, or you will lose access to Canvas and email: http://univ-login-reset.password.com""",
            "question": "What should you do with this email?",
            "options": [
                "Open it and follow the reset link to secure my account.",
                "Ignore the email as it's spam."
            ],
            "correct": 1,
            "explanation": """This message appears untrustworthy because it uses urgent pressure, an unfamiliar URL, and a generic greeting. Go to the official portal manually or contact IT instead of opening links."""
        },
        {
            "id": "email4",
            "message": """Subject: Scholarship Award
            From: awards@scholarship-office.com
            
            Congratulations — ₱2,000 Student Grant Awarded! 
            Hello, you have been selected to receive a student grant. Please download and fill out the attached award form and reply within 48 hours to claim funds.
            File: Award_Form.pdf.""",
            "question": "Should you download the attachment to claim the grant?",
            "options": [
                "Verify the award using the scholarship office's official contact information.",
                "Open it and download the attachment to claim the grant."
            ],
            "correct": 0,
            "explanation": """This message may be a potential scam because it offers unexpected money and asks for sensitive information via an attachment. Confirm the award through the scholarship office's published phone number or website."""
        },
        {
            "id": "email5",
            "message": """Subject: Overdue Tuition Payment — Immediate Payment Required
            From: accounts@univ-payments.com
            
            Dear Student, 
            Our records show an overdue tuition invoice. Please view and pay here: http://pay-university.tuition/payinvoice?id=123""",
            "question": "Should you open this email or ignore it?",
            "options": [
                "Report the email as spam.",
                "View the link to pay the invoice."
            ],
            "correct": 0,
            "explanation": """This appears to be an unauthorized billing attempt due to the external link, scare tactic, and mismatched sender address."""
        }
    ],
    "Gaming": [
        {
            "id": "gaming1",
            "message": """You receive a message claiming you've won free skins and exclusive items:
            Congratulations! You've won rare items. Claim them now before your prize expires.
            https://mlbb-free-giveaway.com/claim""",
            "question": "Is this a safe giveaway? What will you do?",
            "options": [
                "Visit the link to get free items.",
                "Ignore the message."
            ],
            "correct": 1,
            "explanation": """This is a fake login page that steal credentials and sometimes 2FA codes."""
        },
        {
            "id": "gaming2",
            "message": """You saw an ad post that offers a  cheat, mod, or skin:
            Get an aimbot — 100% undetected. Download here:
            https://tinyurl.com/free-aimbot2025""",
            "question": "Should you download it?",
            "options": [
                "Report the ad as scam.",
                "Download the application through the link."
            ],
            "correct": 0,
            "explanation": """This is a type of malware that will steal credentials or compromises your PC, and can also get you banned."""
        },
        {
            "id": "gaming3",
            "message": """You receive a new message concerning your account:
            Hello, this is Game Support. Your account is flagged, please send your password and the 6-digit code to avoid suspension.
            Link: gamesupport-helpdesk@outlook.com""",
            "question": "How will you act on this?",
            "options" : [
                "Block the person behind the message.",
                "Send the needed details to secure my account."
            ],
            "correct": 0,
            "explanation": """This is a phishing message. Real support never asks for passwords or verification codes."""
        },
        {
            "id": "gaming4",
            "message": """You receive a message from the official Riot Games Discord server:
            Ready to join the action? Download VALORANT now and start climbing the ranks!
            https://playvalorant.com""",
            "question": "Is this a safe way to download a game?",
            "options": [
                "Ignore the message as the link is suspicious.",
                "Click the link to download the game."
            ],
            "correct": 1,
            "explanation": """This is flagged safe as the message has HTTPS-secured link with a recognizable domain, and it came from the official server."""
        },
        {
            "id": "gaming5",
            "message": """You receive a message through an in-game notification and official Facebook post:
            Think you've got what it takes to be a champion? Join the MLBB Regional Cup now and win up to ₱1,000!
            Register here: https://esports.mobilelegends.com""",
            "question": "Should you enter? What will you do?",
            "options": [
                "Enter now to win a prize.",
                "Decline as it's a fake post."
            ],
            "correct": 0,
            "explanation": """The message came from the official account and there's no excessive personal info or suspicious payment requests."""
        }
    ],
    "Password Security": [
        {
            "id": "pass1",
            "message": """You use the same password for all of your social medias, and bank accounts.""",
            "question": "Is this okay?",
            "options": [
                "Yes, easier to remember.",
                "No, use different passwords"
            ],
            "correct": 1,
            "explanation": """This is not a good habit as if one account gets hacked, others can be hacked too. 
            Always use different passwords for safety."""
        },
        {
            "id": "pass2",
            "message": """Your bank's mobile app asks you to re-enter your password and set up fingerprint login while you're inside the app.""",
            "question": "Is this safe?",
            "options": [
                "Yes, it's a normal security setup.",
                "No, don't type anything."
            ],
            "correct": 0,
            "explanation": """It's safe because it happens within the official app, not through a message or outside website."""
        },
        {
            "id": "pass3",
            "message": """You wrote your passwords on a sticky note and placed it on your monitor so you won't forget.""",
            "question": "Is this safe?",
            "options": [
                "Yes, it's convenient.",
                "No, others can easily see or take it."
            ],
            "correct": 1,
            "explanation": """Passwords should be kept private. Use a password manager or keep them in a secure location."""
        },
        {
            "id": "pass4",
            "message": """You get an email from your company's IT team asking you to set up 2-step verification. 
            The message came from the official IT email using your company's domain.""",
            "question": "Is this safe?",
            "options": [
                "Yes, it's safe to follow the instruction.",
                "No, don't follow any setup instructions."
            ],
            "correct": 0,
            "explanation": """It's safe because the message is from your company's verified IT email, uses a secure connection, and the request is part of official company security setup."""
        },
        {
            "id": "pass5",
            "message": """You make your password “123456” so it's easy to remember.""",
            "question": "Good or bad?",
            "options": [
                "Good, it's easy to type.",
                "Bad, the password is too weak."
            ],
            "correct": 1,
            "explanation": """Weak passwords are easy to guess or hack so use strong passwords with combination of letters, numbers, and symbols on it."""
        }
    ]
}

def shuffle(questions):
    shuffled = questions.copy()
    random.shuffle(shuffled)
    return shuffled

category_images = {
    "Social Media": "images/social_media.png",
    "Email": "images/email.png",
    "Gaming": "images/gaming.png",
    "Password Security": "images/password_security.png"
}

category_info = {
    "Social Media": """Learn to spot fake profiles, suspicious messages, and malicious links shared on platforms like Facebook, Instagram, or X (Twitter). Users are shown sample posts or DMs and must identify which ones are potential phishing attempts.""",
    "Email": """Simulates common phishing emails disguised as messages from banks, delivery services, or employers. Users practice identifying spoofed addresses, urgent tone, or fake attachments before they cause harm.""",
    "Gaming": """Focuses on in-game scams, fake giveaways, and phishing through chat links. Teaches players to recognize malicious URLs and protect their game accounts from hijacking.""",
    "Password Security": """Covers how phishing tricks users into revealing passwords on fake login pages. Users learn how to verify URLs, use strong unique passwords, and enable multi-factor authentication."""
}

category_bg = {
    "Social Media": "images/socialmediabg.png",
    "Email": "images/emailbg.png",
    "Gaming": "images/gamingbg.png",
    "Password Security": "images/passwordsecbg.png"
}


