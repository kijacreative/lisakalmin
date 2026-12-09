#!/usr/bin/env python3
"""Build the branded "10 Principles of Abundance" PDF.

Writes outreach/abundance/principles.html, then prints it with headless Chrome to
abundance/10-principles-of-abundance.pdf (served at /abundance/10-principles-of-abundance.pdf).

    python3 outreach/abundance/build.py
"""
import html, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / 'outreach/abundance/principles.html'
OUT = ROOT / 'abundance/10-principles-of-abundance.pdf'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

PRINCIPLES = ['Setting Goals', 'Vision Boards and Treasure Maps', 'Affirmations', 'Integrity',
              'Visualization', 'Declaration', 'Certainty', 'Enthusiasm', 'Persistence', 'Meditation']

e = html.escape
pages = []
pno = [0]


def page(body, cls=''):
    pno[0] += 1
    n = pno[0]
    if 'dark' in cls:
        chrome = ''
    else:
        chrome = ('<header class="ph"><span class="logo"></span><span>The 10 Principles of Abundance</span></header>'
                  f'<footer class="pf"><span>Property of Lisa Kalmin. Copies need permission.</span><span>lisakalmin.com · {n}</span></footer>')
    pages.append(f'<section class="page {cls}">{chrome}<div class="body">{body}</div></section>')


def ptitle(num, name, sub=''):
    s = f'<p class="kick">Principle {num} of 10</p>' if num else ''
    return f'{s}<h2 class="pt"><span class="num">{num}</span>{e(name)}</h2>' + (f'<p class="sub">{sub}</p>' if sub else '') + '<hr class="rule">'


def paras(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


def lines(n, cls='ln'):
    return '<ol class="%s">%s</ol>' % (cls, '<li></li>' * n)


# 1. Cover
page('''
<span class="stack"></span>
<div class="cv">
<p class="kick light">A workbook from Lisa Kalmin</p>
<h1>The 10 Principles<br>of Abundance</h1>
<hr class="rule">
<p class="cvlead">Timeless practices that open the flow of abundance in your life, with worksheets to put them to work.</p>
</div>
<span class="lotus"></span>
<p class="cvfoot">Lisa Kalmin · Breakthrough Coach · lisakalmin.com</p>
''', 'dark cover')

# 2. Welcome and the ten
items = ''.join(f'<li><span>{i + 1:02d}</span>{e(p)}</li>' for i, p in enumerate(PRINCIPLES))
page(f'''
<p class="kick">Welcome</p>
<h2 class="pt">These principles are not new.</h2>
<hr class="rule">
<p class="lead">They are timeless principles and disciplines that open the flow of abundance in your life. The Universe by its very nature is abundant. It is that it is. We are either allowing the flow or we are blocking the flow of abundance. These principles will support you in allowing and attracting the flow of abundance in your life!</p>
<ol class="ten">{items}</ol>
<div class="sign">
<p class="enjoy">Enjoy!</p>
<p><b>Lisa Kalmin</b><br>Transformational Coach, Trainer and Mindset Wizard<br>Author, <i>The Problem Is How You See The Problem</i></p>
</div>
''')

# 3-4. Goals
page(ptitle(1, 'Setting and Achieving Goals') + paras(
    'Creating goals allows you to make life into an enjoyable game, and enables you to consciously focus your creativity in the specific direction that you would like to move.',
    'Remember that goals are arbitrary and are created to assist you in experiencing growth and fulfillment. Many people make them into burdens, and so deny themselves satisfaction. Others take their goals so lightly that they cannot fully actualize them. It is important to choose them honestly and remember to be true to your inner self always.',
    'Without goals, a person will drift through life without direction; and without a vehicle for self-expression, a person will deny himself or herself access to the optimum satisfaction that comes from moving towards and achieving goals. It is important to use goals in an allowing way without becoming obsessed by them. Use them; avoid being used by them.',
    'Write down what you want out of life. How much money? What kind of relationship? What kind of work? Then, write down which steps are necessary to achieve these goals. Play with them. You might even try an outrageous goal to loosen up your point of view. Then begin to review and refine them. Remember, you can always change them. Be specific. Goals occur in time and space and thus have a specific ending point.',
))
page('<p class="kick">Principle 1, continued</p>' + paras(
    'The effectiveness of goals in creating movement in your life can be enhanced by writing them in the form of affirmations. For example, let’s say your goal is to take a vacation trip to Europe. An affirmation would state, “I am spending three enjoyable weeks traveling through Europe in the spring and I have enough money to pay all the expenses.” If your goal is to obtain a new car, a suitable affirmation might be, “I now enjoy driving my new Mercedes which I own free and clear.”',
    'Reading the goals, written as affirmations, 3 times each day will accelerate the process whereby they are manifested in your life. The creative process can be intensified even further by allowing a clear image to form in your mind of each one as you read it.',
    'If you can’t think of any goals, recognize that you are unconsciously creating a barrier. This can be experienced as ideas such as “I could never do that…,” “What’s the use, I couldn’t have it anyway,” “Goals stand in the way of higher consciousness,” and so on. It is not necessary to make the choosing of a goal complicated, and it is not necessary to have a Ph.D. to make a choice.',
) + '<blockquote>Remember, it is okay to have goals and it is okay to have what you want in life!</blockquote>'
  + '<div class="tip"><b>How to use the next pages</b><span>Write ten goals for each time frame, from ten years down to next week. Then rewrite your favorites as affirmations and read them three times a day.</span></div>')

# 5-8. Goals worksheets, two time frames a page
frames = ['the next 10 years', 'the next 5 years', 'the next 2 years', 'the next year',
          'the next 6 months', 'the next month', 'the next week']
for i in range(0, len(frames), 2):
    blocks = ''
    for f in frames[i:i + 2]:
        blocks += f'<div class="ws"><p class="kick">Goals worksheet</p><h3>My goals for {f} are:</h3>{lines(10)}</div>'
    if len(frames[i:i + 2]) == 1:
        blocks += ('<div class="ws"><p class="kick">Make it an affirmation</p><h3>My favorite goal, written as if it is already so:</h3>'
                   + lines(4) + '<p class="note">Read it aloud three times a day, morning, midday and night, and see it clearly as you do.</p></div>')
    page(blocks, 'wsp')

# 9-10. Treasure maps
steps = [
    ('Choose your goal.', 'Paste an image of your goal in the center of your Treasure Map. You may draw it, take a picture of it, or cut it out of magazines, newspapers, etc. so that it represents your choice in its most ideal and complete form. Do not attempt to show how it will happen. Do not allow your image to reflect your doubts or uncertainties.'),
    ('Make it BIG or small.', 'Make your Treasure Map whatever size is appropriate for you. It can cover an entire wall of your house, or it can be wallet size. Some people make small maps to use as book markers. You will know it is the right size when you begin to feel the results each time you look at your map.'),
    ('Put yourself in it.', 'Paste a recent photo of yourself being, doing, or having the desired result on the map. Draw a picture of yourself in your new relationship, new job, or sitting in the lotus position with a serene expression of enlightenment. Put yourself in the driver’s seat.'),
    ('Use colors', 'to add power to your map. Colors vividly increase the impact of the image on your consciousness.'),
    ('Make it look real', 'to you, however that is.'),
    ('Keep it simple', 'and uncluttered. If it is filled with too much stuff it will communicate confusion, which may then manifest.'),
    ('Graphically portray the Infinite', 'and your connection with it in a symbol that is real for you. Whatever is the ultimate source for you, whether it be universal energy, infinite intelligence, God, Christ, or the Buddha, put a symbol or indicate where it will come from so you retain a true perspective. The everyday world is not your source. Some people use the sun as a symbol, others prefer a cross.'),
    ('Be sure to include some money', 'so you won’t get stuck with a lot of expenses and bills when the object of your desire appears in your life. Draw dollar signs or pictures of money on your Map. You may want to write yourself a check for a large future amount that you are committed to creating and sourcing.'),
    ('Put appropriate affirmations on it.', 'If you want a new Mercedes-Benz, an appropriate affirmation might be “I now own a beautiful new Mercedes-Benz and I enjoy it greatly.”'),
]
steps_html = lambda a, b: '<ol class="steps" start="%d">%s</ol>' % (a + 1, ''.join(f'<li><b>{e(t)}</b> {e(d)}</li>' for t, d in steps[a:b]))
page(ptitle(2, 'Vision Boards and Treasure Maps') + paras(
    'Treasure Maps are a visual tool for creating the inner experience of a desired result. They are extremely effective in forming a sharp, clear picture of your goal. You and the people and the things necessary to the actualization of the image gravitate together like magnets to manifest what you want to realize.',
    'Here are some simple guidelines to assist you in producing the most effective Treasure Maps in order to get the most satisfying results.') + steps_html(0, 4))
page('<p class="kick">Principle 2, continued</p>' + steps_html(4, 9) + paras(
    'Just creating your Treasure Map will initiate the process. For maximum results, it is important that you spend a few quiet moments looking at your map every day. The best times are just before you go to sleep and just after you wake up. Each time you contemplate it you intensify the creative process.',
    'You can accelerate the process by bringing the image of your Treasure Map to mind from time to time throughout the day.',
    'Treasure Maps enable you to consciously begin to create your world the way that you want it to be instead of unconsciously allowing your conditioned responses to create it some other way. Thus they are also a valuable tool for dissolving barriers to a more abundant, fulfilling life.'))

# 11. Affirmations
page(ptitle(3, 'Writing Your Own Affirmations') + paras(
    'An affirmation is a statement that something is already so. It is a created seed planted in the here and now that will grow with the unfolding of life. It is not intended to change what already exists, but to create the desired result afresh.',
    'When writing your own affirmations, it is very important to remember that you are planting a seed and that seed must carry exactly the information in it that you want to see grow into the result that you desire. Here are some suggestions:') +
    '<ul class="guide">'
    '<li><b>Write it in the present.</b> Never in the future, or it may remain in the future. If you want a house for yourself you would write “I now own the most appropriate, satisfying house for me.”</li>'
    '<li><b>Phrase it in the positive.</b> Avoid affirming what you don’t want; do affirm what you do want. Instead of writing “My painful backache doesn’t bother me anymore,” it would be much more effective to write “My back feels wonderful.” Energize what you do want and so cut off the flow of energy to the unwanted condition.</li>'
    '<li><b>Create something new and fresh.</b> You are not trying to manipulate, redo, or change an existing condition. This requires acceptance of what is. Use the affirmation without relating it to an existing condition or thing, positive or negative.</li>'
    '<li><b>Avoid having to have the result.</b> When you feel that you must have something you automatically energize the opposite by resisting it. For optimum results, be willing for any condition or thing to manifest. Then go ahead and enthusiastically affirm your goal.</li>'
    '</ul>' + paras('Create your own affirmations, or choose the ones appropriate for you from the pages that follow, then read them aloud to yourself while you visualize and experience the affirmation taking place.'))

AFF = {
    'Clearing': ['It is okay for me to complete and release my entire past. It is now complete and I am free of it!', 'I forgive myself for all the wrongs I have ever done. I am now free!', 'I now completely forgive and release my parents for everything they have done to me. I am now free!', 'I do not need to try and get people to love and like me. They now just naturally love and like me. I am lovable!', 'I do not depend on anything or anyone for my prosperity. People and conditions are channels for my limitless prosperity and the abundance of the universe is my resource.', 'All barriers to the full expression and enjoyment of my limitless abundance are now dissolved. I am prosperous!', 'I see clearly and I am the master of my life, free to make my own choices.', 'I now let go of and dissolve all my worn out limiting decisions, beliefs, goals, attitudes, situations, and relationships. I am rich, free, and happy.', 'I now let go of and dissolve all my accumulated guilt, fear, resentment, disappointment, and grudges. I am rich, well, and happy!', 'I now dissolve all my compulsive, unwanted habits. I am free and clear!', 'Releasing, dissolving, and completing things that are behind, I now move forward in clear realization that I am the master of my life, free to create and uncreate what I want.'],
    'Opening Up': ['This is a rich universe and there is plenty for you and me now!', 'I accept my vast wealth and natural state of abundance.', 'It is okay for me to be as prosperous as I want. I now accept my unlimited wealth.', 'Abundance is my true state of being. I now claim, accept, and express it fully and joyously!', 'It is okay for me to have fun! I accept a joyous and fun life now!', 'I now take full accountability for being, doing, and having what I want!', 'I am perfectly all right the way I am! And I can improve my self-expression as much as I like.', 'I deserve the very best in life! I am now manifesting the very best in life, which is a service to all.', 'I deserve to be as prosperous as I like!', 'There isn’t anything “too good” to be true, or “too good” to expand in richness and beauty.', 'I can have anything I truly desire. The limitless resources of the universe are at my fingertips.', 'It is okay for me to be happy and feel good. I do!', 'It is okay for me to be enthusiastic. I am enthusiastic!', 'I have the potential to know anything. I now know!', 'I have the potential to be, do, and have anything. I am free and powerful!'],
    'Self-Expression': ['I am dynamically self-expressive.', 'I am an effective public speaker.', 'I communicate clearly and effectively.', 'I express myself with certainty and poise.', 'I am relaxed, poised, and confident before any number of people and under any circumstances.', 'It is okay for me to say “no,” and I do so easily and appropriately.', 'It is okay for me to ask for what I want and I do so easily and appropriately.', 'I say the right thing at the right time.', 'It is okay if others disagree with me.', 'I am grounded in my communication.', 'It is all right if I choose to get angry. I can express my anger constructively.', 'I do not have to impress anyone and I can be as impressive as I like.'],
    'Self-Esteem': ['I am a powerful, loving, and creative being and I can handle it.', 'I am a radiantly beautiful and wondrous cosmic being.', 'I am pleased with myself.', 'I remain true to myself always.', 'I am full of integrity.', 'My thoughts, feelings, and experiences are just as valid as anyone else’s.', 'I am a valuable contribution to life.', 'I have a radiant and irresistible personality.', 'I am strong and courageous.', 'I am competent and I know it.', 'It is okay if others try to make me wrong. I can handle it! I am perfectly all right the way I am.', 'I am whole and complete.', 'I am beautiful and I accept this.', 'I know and I know that I know! It’s okay for me to know.', 'I am worthwhile and loving being with clear purposes and direction.', 'I am inspired and inspiring.', 'I am interested and interesting.', 'I am sensitive and receptive.', 'I am dynamically energetic and enterprising.', 'I am the master of my life.', 'I manifest greater and greater personal growth every day.', 'I love, trust, and accept me!', 'It is okay for me to have my point of view. I do not have to defend it.', 'I accept myself as a happy, joyous person.', 'I create my own future.'],
    'Happiness': ['I am happy!', 'It is okay for me to have fun and enjoy myself and I do!', 'I am now irresistibly drawn to my most appropriate place, work, and friends.', 'I am fulfilled.', 'My life is a joyous adventure!', 'Every phase of my life is sparklingly aglow with love, beauty, and success.', 'I am free to create and uncreate any problems I want.'],
    'Integrity': ['I keep my agreements easily and joyously.', 'I am accountable.', 'I remain true to myself always.', 'I trust my intuitive knowing.', 'I operate ethically and with complete integrity.', 'I choose everything to be just as it is right now!', 'I am completely trustworthy, loyal, and reliable.', 'I am always easily on time.', 'I stay on purpose easily and joyously.', 'I complete all that I undertake easily and joyously.', 'I am well organized in all aspects of my life.', 'I communicate clearly and confidently what is true for me.', 'I do not allow myself to be taken advantage of.', 'I do not take advantage of others.', 'I get my jobs and projects done enjoyably and on time.'],
    'Wealth and Money': ['Infinite riches are now steadily and freely flowing into my life.', 'I now have more than enough money for my own personal use.', 'I am rich, in consciousness and in manifestation! And it is okay!', 'I now have a satisfying monthly income of $<span class="blank"></span>.', 'I now accept infinite abundance.', 'I am rich, well, and happy.', 'Large sums of money, big happy financial surprises, and rich appropriate gifts now come to me in totally satisfying and harmonious ways for my own personal use! I accept this fully.', 'I give thanks for the immediate, complete payment of all financial obligations now in totally satisfying and harmonious ways.', 'I have an unfailing, free-flowing, and ever-expanding financial income now!', 'Every day I am growing more and more financially prosperous!'],
    'Success': ['I am successful in all that I do.', 'I now fully utilize and embody the Principles of Abundance and Prosperity, and I fully accept my immediate prosperous results.', 'The whole universe is behind me, assisting me to expand and to be more prosperous in totally satisfying and harmonious ways.', 'I see myself and others as successful and effective.', 'It is all right for me to be successful. I accept success.', 'I always get the most satisfying results.', 'I am in the right place at the right time, with everything I need!', 'I am willing to fail, yet I always succeed!', 'I manage people and affairs wisely.', 'It is all right for me to be in a position of authority. I handle power wisely and effectively.', 'The degree of success and abundance I experience is dependent solely on how much I envision, create, and accept.', 'The infinite intelligence that I am always guides my financial affairs to greater and greater success.', 'New and satisfying channels of ideas and wealth now open to me.', 'My work is a beautiful service to all.', 'My work grows more prosperous, satisfying and successful every day.', 'I deserve to win and prosper at everything I do, and I do!', 'My affirmations are always dynamically effective.'],
    'Relationship and Love': ['I love, admire, and respect people and they love, admire, and respect me.', 'I enjoy people and people enjoy me.', 'I serve and am served.', 'People love, appreciate, and support me.', 'I accept others and they accept me.'],
    'Declarations': ['I now declare <span class="blank"></span>. So be it. So it is.', 'I now declare that all barriers and obstacles to my specifically listed goals are now completely dissolved. So be it. So it is.', 'I now declare that I am the master of my life, richly prosperous and successful in all that I do. So be it. So it is.'],
    'Miscellaneous': ['My treasure maps are dynamically powerful and effective.', 'I always remember names easily and with complete accuracy.', 'I recall everything as needed.', 'I take feedback easily.', 'It is all right for people to assist me and to contribute to my life.', 'I always have a safe, convenient, and satisfying parking place.', 'There is beauty, order, and harmony in the universe, and I am part of it.', 'I give freely, fully and wisely. As a natural result, I am richly prospered.', 'The infinite intelligence that I am opens up and reveals ways even when there appears to be no way!'],
}


def aff(cat):
    # text is trusted copy with a little markup (the blank lines), so it is not escaped
    return f'<div class="cat"><h3>{e(cat)}</h3><ol>' + ''.join(f'<li>{t}</li>' for t in AFF[cat]) + '</ol></div>'


AFF_PAGES = [['Clearing', 'Opening Up'], ['Self-Expression', 'Self-Esteem'], ['Happiness', 'Integrity', 'Relationship and Love'],
             ['Wealth and Money', 'Success'], ['Declarations', 'Miscellaneous']]
for i, cats in enumerate(AFF_PAGES):
    head = '<p class="kick">Affirmations to choose from</p>' + ('<h2 class="pt sm">Read them aloud. Feel them as already so.</h2><hr class="rule">' if i == 0 else '')
    extra = ''
    if cats[-1] == 'Miscellaneous':
        extra = '<div class="ws"><h3>My own affirmations:</h3>' + lines(6) + '</div>'
    page(head + '<div class="cols">' + ''.join(aff(c) for c in cats) + '</div>' + extra, 'aff')

# Integrity
page(ptitle(4, 'Integrity') + paras(
    'Integrity is wholeness, being true to yourself. Thus it means operating from ethical principles which foster trust, respect, and well-being in your life and with others. Integrity is keeping agreements with yourself and others and being responsible for your life and not blaming others. To enhance integrity, you could clean up misunderstandings, old business, incomplete action, and broken agreements. Being consistent increases integrity; so does achieving optimum health and vitality. Abundance is a natural result of integrity, of being in harmony with the nature of life as expansive, giving, abundant, and ethical.',
    'List incompletions (personal, career, financial, relationships) that you are committed to completing. You may not “pay” all the money you owe back, however you are in communication or in an agreement with the person or organization to which you owe money.') +
    '<p class="ask">List the incompletion, the action you will take and the date it will be complete.</p>'
    '<table class="grid"><thead><tr><th>Incompletion</th><th>The action I will take</th><th>Complete by</th></tr></thead><tbody>'
    + '<tr><td></td><td></td><td></td></tr>' * 8 + '</tbody></table>')

# Visualization + Declaration
page(ptitle(5, 'Visualization') + paras(
    'Visualization is forming a mental picture of the result you want in its complete form and having the intention that it will manifest in reality. This sharpens and clarifies your goal into a specific form and also energizes it. The deeper it is in your consciousness, the more powerful is the transmitted form. Visualization evolves out of the creative stage of choosing your own goals. This is one of the most powerful principles, especially when practiced in the meditative state.',
    'Once you are clear on your vision, write it out and read it 2 to 3 times per day out loud to yourself (and share it with others!) You may want to record it on your phone and listen to it daily. Remember to feel the “good” feelings that you would feel having manifested your vision!')
    + '<div class="spacer"></div>' + ptitle(6, 'Declaration') + paras(
    'Declaration is affirming that the universe has the resources to manifest your choice or goal. A declaration is made in a surrendering way; do not attempt to force the universe to give you what you want; remember to persist with full intention of realizing your goal. When declaring, be very certain of the ability of the universe to assist you, and also know that the result may come in unexpected ways.',
    'Using the words “I am” or “I am committed to creating” is very powerful. The words “I am” are a directive to the Universe, so be present to what you put after the words I am.'))

# Certainty + Enthusiasm
page(ptitle(7, 'Certainty') + paras(
    'Certainty is an inner state manifesting itself as self-confidence. Certainty arises from knowing and accepting who you are, trusting yourself and your abilities, being clear about your goals and purposes, and keeping agreements. Certainty comes from being consistent, and consistency leads to accountability, integrity, and respect. One who has certainty will easily be supported and trusted by others.')
    + '<p class="ask">Look at areas of your life where you exhibit certainty. What are the common threads? Where are you not exhibiting certainty? Where could you enhance your certainty and expand this quality?</p>' + lines(4, 'ln plain')
    + '<div class="spacer"></div>' + ptitle(8, 'Enthusiasm', 'I see abundance everywhere!') + paras(
    'Enthusiasm refers to showing excitement and passion in or about something. Genuine enthusiasm is infectious and inspires others to give support. Enthusiasm comes from confidence in your abilities and goals, dedication to your growth, and appreciation and respect for yourself and others. Enthusiasm increases your ability to be persistent in overcoming the obstacles you face while working toward a goal.',
    'And enthusiasm can be chosen! Practice being totally enthusiastic for an entire day. Be your dog!'))

# Persistence
page(ptitle(9, 'Persistence') + paras(
    'Persistence means the continued choosing of a goal. It takes dedication and commitment to persist in dealing with each obstacle and consideration you meet in achieving a goal. Achieving goals in a persistent, surrendering way will facilitate moving through barriers toward greater personal growth as well as creating the success inherent in achievement.')
    + '<p class="ask">Think of an area of life where you have been persistent, even if the obstacles were difficult.</p>'
    + ''.join(f'<div class="q"><p>{q}</p>{lines(3, "ln plain")}</div>' for q in [
        'What was the driving force that kept you going?', 'What did it take from you?',
        'Where could you apply that same persistence and follow through in your life now?', 'What would be the possibility?']))

# Meditation
page(ptitle(10, 'Meditation') + paras(
    'Meditation is an inward focus of attention. At an inner level, your awareness is greatly expanded, and thus the intention to manifest goals is intensified at that level. While meditating on a desired goal, it is important to also experience that goal as complete.',
    'Meditation has been practiced for thousands of years. Meditation originally was meant to help deepen understanding of the sacred and mystical forces of life. Now, meditation is commonly used for relaxation, stress reduction and manifestation.',
    'During meditation, you focus your attention and become aware of the stream of thoughts that may be crowding your mind and causing stress.')
    + '<p class="ask">Emotional benefits of meditation include:</p><ul class="dots">' + ''.join(f'<li>{b}</li>' for b in [
        'Gaining a new perspective on stressful situations', 'Building skills to manage your stress', 'Increasing self-awareness',
        'Focusing on the present', 'Reducing negative emotions', 'Increasing imagination and creativity', 'Increasing patience and tolerance']) + '</ul>'
    + paras('There are many physical benefits as well, including boosting your immune system and reducing anxiety.'))

# Closing
page('''
<span class="lotus big"></span>
<div class="cv close">
<p class="kick light">Your next 30 days</p>
<h2>These principles will only work if put into action with authenticity and commitment.</h2>
<hr class="rule">
<p class="cvlead">I invite you to spend the next 30 days dedicating yourself to these principles and practicing them daily. See what abundance the Universe has in store for you!</p>
<p class="sig">With love, Lisa</p>
</div>
<div class="more">
<p class="kick light">Keep going with Lisa</p>
<p><b>Coaching</b> lisakalmin.com/coaching</p>
<p><b>The book</b> <i>The Problem Is How You See The Problem</i>, lisakalmin.com/book/chapter-1</p>
<p><b>Say hello</b> support@lisakalmin.com</p>
</div>
<span class="stack sm"></span>
''', 'dark closing')

CSS = r'''
@page{size:8.5in 11in;margin:0}
:root{--deep:#141B16;--forest:#2F3B33;--forest-d:#232C26;--oat:#F8F4EC;--paper:#FDFBF7;--linen:#E9E3D6;--sage-l:#DDE3D3;--mid:#56635B;--rule:#C9D1C1;--rose:#A04E5C;--rose-m:#C27A88;--rose-l:#E3B5BC;--blush:#F1DCDF}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font:400 11pt/1.55 'Jost',sans-serif;color:var(--forest-d);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{position:relative;width:8.5in;height:11in;overflow:hidden;background:var(--oat);break-after:page;padding:1.05in .85in .8in}
.page:last-child{break-after:auto}
p{margin:0}
.body>*+*{margin-top:12pt}
.ph{position:absolute;left:.85in;right:.85in;top:.42in;display:flex;justify-content:space-between;align-items:center;font-size:8pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mid);padding-bottom:9pt;border-bottom:1px solid var(--rule)}
.ph .logo{width:1.55in;aspect-ratio:440/74;background:var(--forest);-webkit-mask:url(@@LOGO@@) left center/contain no-repeat;mask:url(@@LOGO@@) left center/contain no-repeat}
.pf{position:absolute;left:.85in;right:.85in;bottom:.4in;display:flex;justify-content:space-between;font-size:8pt;color:var(--mid)}
.kick{font-size:8.5pt;letter-spacing:.26em;text-transform:uppercase;color:var(--rose);font-weight:500}
.kick.light{color:var(--rose-l)}
.pt{font:800 25pt/1.08 'Plus Jakarta Sans',sans-serif;letter-spacing:-.02em;color:var(--forest);margin-top:6pt!important;display:flex;align-items:baseline;gap:12pt}
.pt.sm{font-size:19pt}
.pt .num{color:var(--rose);font-size:25pt}
.pt .num:empty{display:none}
.sub{font:700 12pt/1.3 'Jost';color:var(--rose);letter-spacing:.06em;text-transform:uppercase}
.rule{width:44pt;height:2px;background:var(--rose);border:0;margin:14pt 0 16pt!important}
.lead{font-size:13pt;line-height:1.55}
blockquote{margin:16pt 0 0;padding:4pt 0 4pt 16pt;border-left:3px solid var(--rose-m);font-style:italic;font-size:13pt;color:var(--forest)}
.tip{margin-top:20pt!important;padding:14pt 18pt;border-radius:12pt;background:var(--sage-l);display:flex;flex-direction:column;gap:4pt}
.tip b{color:var(--forest)}
.ask{font-weight:700;color:var(--forest)}
.spacer{height:14pt}
/* cover and closing */
.dark{background:var(--forest);color:var(--oat);padding:.9in .85in}
.dark .body{height:100%;display:flex;flex-direction:column}
.stack{display:block;width:2.4in;aspect-ratio:1594/822;background:var(--oat);-webkit-mask:url(@@STACK@@) center/contain no-repeat;mask:url(@@STACK@@) center/contain no-repeat}
.stack.sm{width:1.5in;margin-top:auto!important;opacity:.9}
.cv{margin-top:1.35in!important}
.cv h1{font:800 46pt/1.0 'Plus Jakarta Sans',sans-serif;letter-spacing:-.025em;margin:10pt 0 0}
.cv h2{font:800 26pt/1.12 'Plus Jakarta Sans',sans-serif;letter-spacing:-.02em;margin:10pt 0 0}
.dark .rule{background:var(--rose-m)}
.cvlead{font-size:15pt;line-height:1.5;color:rgba(248,244,236,.85);max-width:5.4in}
.lotus{position:absolute;right:-.5in;bottom:-.2in;width:5.2in;aspect-ratio:571/425;background:var(--rose-l);opacity:.16;-webkit-mask:url(@@LOTUS@@) center/contain no-repeat;mask:url(@@LOTUS@@) center/contain no-repeat}
.cvfoot{margin-top:auto!important;font-size:9pt;letter-spacing:.22em;text-transform:uppercase;color:var(--rose-l)}
.closing .cv{margin-top:.2in!important}
.sig{margin-top:18pt!important;font:italic 400 16pt 'Jost';color:var(--rose-l)}
.more{margin-top:.6in!important;padding-top:16pt;border-top:1px solid rgba(227,181,188,.3);display:flex;flex-direction:column;gap:6pt;font-size:11pt;color:rgba(248,244,236,.85)}
.more b{display:inline-block;width:1.05in;color:var(--oat)}
.lotus.big{top:-.4in;bottom:auto;right:-1in;width:6in}
/* welcome */
.ten{list-style:none;margin:20pt 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:0 24pt}
.ten li{display:flex;gap:12pt;align-items:baseline;padding:8pt 0;border-bottom:1px solid var(--rule);font-weight:500;font-size:12.5pt;color:var(--forest)}
.ten li span{font:800 11pt 'Plus Jakarta Sans';color:var(--rose)}
.sign{margin-top:26pt!important;display:flex;flex-direction:column;gap:6pt;font-size:10.5pt;color:var(--mid)}
.sign b{color:var(--forest);font-size:11.5pt}
.enjoy{font:italic 400 18pt 'Jost';color:var(--rose)}
/* worksheets */
.wsp .body{display:flex;flex-direction:column;gap:22pt}
.wsp .body>*+*{margin-top:0}
.ws h3{font:800 14pt/1.25 'Plus Jakarta Sans';color:var(--forest);margin:4pt 0 4pt}
.ln{margin:0;padding:0 0 0 22pt;font-size:9pt;color:var(--mid)}
.ln li{height:25pt;border-bottom:1px solid var(--rule)}
.ln li::marker{color:var(--rose);font-weight:700}
.ln.plain{list-style:none;padding:0}
.note{margin-top:10pt;font-size:10pt;color:var(--mid);font-style:italic}
/* treasure map steps */
.steps{margin:14pt 0 0;padding:0;list-style:none}
.steps li{position:relative;padding:0 0 10pt 28pt}
.steps li::before{content:attr(data-n);position:absolute;left:0;top:0;font:800 11pt/1.55 'Plus Jakarta Sans';color:var(--rose)}
.steps li b{color:var(--forest)}
/* affirmations */
.guide{margin:14pt 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:9pt}
.guide li{padding:10pt 14pt;border-left:3px solid var(--rose-m);background:var(--paper);border-radius:0 8pt 8pt 0}
.guide b{color:var(--forest)}
.aff .body{font-size:10pt;line-height:1.45}
.cols{column-count:2;column-gap:26pt;column-fill:balance;margin-top:12pt!important}
.aff .ws{margin-top:0!important}
.cat{margin-bottom:12pt}
.cat h3{font:800 11pt 'Plus Jakarta Sans';letter-spacing:.08em;text-transform:uppercase;color:var(--rose);margin:0 0 4pt;break-after:avoid}
.cat ol{margin:0;padding-left:18pt}
.cat li{margin:0 0 3pt;break-inside:avoid}
.cat li::marker{color:var(--mid);font-size:9pt}
.blank{display:inline-block;width:1.3in;border-bottom:1px solid var(--forest-d);vertical-align:baseline;height:1em}
/* integrity table */
.grid{width:100%;border-collapse:collapse;margin-top:10pt!important;font-size:9.5pt}
.grid th{text-align:left;font-weight:700;color:var(--oat);background:var(--forest);padding:6pt 10pt}
.grid th:first-child{border-radius:6pt 0 0 0}.grid th:last-child{border-radius:0 6pt 0 0;width:1.2in}
.grid td{height:27pt;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule);background:var(--paper)}
.grid td:last-child{border-right:0}
.q{margin-top:12pt!important}
.q p{font-style:italic;color:var(--forest)}
.dots{margin:6pt 0 0;padding-left:18pt;columns:2;column-gap:20pt}
.dots li{margin-bottom:3pt}
.dots li::marker{color:var(--rose)}
'''

doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The 10 Principles of Abundance | Lisa Kalmin</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,400;0,500;0,700;1,400&family=Plus+Jakarta+Sans:wght@800&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''

# number the treasure-map steps (the list is split across two pages)
import re, base64
for key, f in [('LOGO', 'email/logo-email.png'), ('STACK', 'img/logo-stacked.png'), ('LOTUS', 'img/lotus.png')]:
    # inline the images: Chrome will not load CSS masks from file:// URLs
    doc = doc.replace(f'@@{key}@@', 'data:image/png;base64,' + base64.b64encode((ROOT / f).read_bytes()).decode())
counter = iter(range(1, 100))
doc = re.sub(r'(<ol class="steps"[^>]*>)(.*?)(</ol>)', lambda m: m.group(1) + re.sub(r'<li>', lambda _: f'<li data-n="{next(counter)}.">', m.group(2)) + m.group(3), doc, flags=re.S)

SRC.write_text(doc)
OUT.parent.mkdir(exist_ok=True)
subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                f'--print-to-pdf={OUT}', SRC.as_uri()], check=True, capture_output=True)
print(OUT, len(pages), 'pages')
