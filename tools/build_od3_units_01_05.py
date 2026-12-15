#!/usr/bin/env python3
"""Build OD3 Units 1-5 from the reviewed knowledge-list content."""

from __future__ import annotations

import html
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


UNITS = [
    {
        "number": 1,
        "title": "How Do People Have Fun?",
        "goal": "Tell how people celebrate, play, and enjoy life around the world.",
        "words": [
            ("festival", "celebrations"), ("folk dance", "celebrations"),
            ("wedding", "celebrations"), ("family reunion", "celebrations"),
            ("fair", "celebrations"), ("race", "sports"), ("team", "sports"),
            ("winner", "sports"), ("score", "sports"), ("player", "sports"),
        ],
        "word_groups": [
            ("celebrations", "Celebrations", "Events and traditions people enjoy together."),
            ("sports", "Sports", "People, results, and events in a game."),
        ],
        "phrases": ["enjoy life", "all over the world", "red envelopes", "Children's Day", "World Cup"],
        "skill_title": "Learn Facts",
        "skill_text": "A fact is true and can be checked. A sentence that begins with “I think” often gives an opinion, not a fact.",
        "skill_examples": [
            ("Fact", "A soccer ball is round."),
            ("Opinion", "I think all soccer balls should be yellow."),
        ],
        "reading_points": [
            "People enjoy festivals, sports, weddings, and family reunions in many parts of the world.",
            "Children may receive money in red envelopes during Chinese New Year.",
            "Families in Korea and Japan celebrate Children's Day on May 5.",
            "Every four years, fans watch their favorite players at the World Cup.",
        ],
        "retell_steps": [
            ("Festivals", "Retell Chinese New Year, Children's Day, and Diwali."),
            ("Sports", "Retell soccer and the World Cup, volleyball, and the Olympics."),
            ("Family Celebrations", "Retell a fifteenth birthday, a wedding, and a family reunion."),
            ("Community Events", "Retell folk dancing and a fair."),
        ],
        "retell_words": ["festival", "Children's Day", "World Cup", "wedding", "family reunion"],
        "retell_story": "People around the world have fun through festivals, sports, family celebrations, and community events.",
        "retell_big_question": "How do people around the world have fun?",
        "mind_map_alt": "Having Fun Around the World reading-retell mind map",
        "mind_map_caption": "Retell the reading from the center idea through the four colored branches.",
        "mind_map_help": [
            ("1 Start in the center", "Say the big idea: people have fun in many ways around the world."),
            ("2 Follow the branches", "Move through Festivals, Sports, Family Celebrations, and Community Events."),
            ("3 Add examples", "Name at least one example from each branch and tell what people do."),
            ("4 Finish clearly", "End by saying that these activities bring people together."),
        ],
        "retell_starters": [
            "People have fun in many ways around the world.",
            "First, people enjoy...",
            "For example,...",
            "Next,...",
            "Finally,...",
            "These activities bring people together.",
        ],
        "retell_model": "People have fun in many ways around the world. First, families celebrate festivals such as Chinese New Year, Children's Day, and Diwali. Next, people enjoy sports such as soccer, volleyball, and the Olympics. Families also have fun at birthdays, weddings, and family reunions. Finally, communities enjoy folk dances and fairs. These activities bring people together.",
        "grammar_title": "Adjectives and -ed / -ing adjectives",
        "grammar_rules": [
            ("Before a noun", "Use an adjective before a noun: an interesting event; a fast runner."),
            ("After linking verbs", "Use adjectives after be, seem, and feel: The dancers seem happy."),
            ("Feelings", "An adjective ending in -ed often tells how a person feels: I was excited."),
            ("Things and events", "An adjective ending in -ing often tells what something is like: The race was exciting."),
        ],
        "grammar_patterns": [
            ("Before a noun", "adjective + noun", "an exciting race"),
            ("After a linking verb", "be / seem / feel + adjective", "The dancers seem happy."),
            ("A person's feeling", "person + be + -ed adjective", "The children were excited."),
            ("A thing or event", "thing + be + -ing adjective", "The race was exciting."),
        ],
        "grammar_examples": [
            "The fair was interesting.",
            "We were interested in the folk dance.",
            "The winner felt proud.",
            "It was a surprising score.",
        ],
        "grammar_watch_out": "Use -ed for how someone feels and -ing for the person, thing, or event that causes the feeling: I am excited. The game is exciting.",
        "grammar_practice": [
            ("The children were ___ by the race.", ["excited", "exciting", "excite"], 0),
            ("The race was ___.", ["excited", "exciting", "excitement"], 1),
            ("Choose the correct sentence.", ["The dancers seem happy.", "The dancers seem happily.", "The dancers happy seem."], 0),
            ("We watched an ___ soccer game.", ["excite", "excited", "exciting"], 2),
        ],
        "expression": "Use two similar adjectives with a comma or and: a good, fast runner / a good and fast runner.",
        "questions": [
            ("Which statement can be checked as a fact rather than a personal opinion?", ["Diwali is the most beautiful festival.", "A soccer team has players who work together.", "Family reunions are more fun than fairs."], 1),
            ("Why does the writer include examples from China, India, Mexico, and Turkey?", ["To show that people around the world enjoy different celebrations.", "To prove that every country celebrates in the same way.", "To explain why sports are better than festivals."], 0),
            ("A child says, 'I felt ___ because the donkey race was ___.' Which pair completes the idea?", ["exciting / excited", "excited / exciting", "excitement / excite"], 1),
            ("Which sentence clearly describes a finished experience?", ["Tomorrow, we visit the fair.", "Every week, we watch a game.", "Last weekend, we watched a folk dance."], 2),
            ("Which detail best supports the idea that community events bring people together?", ["People meet at fairs to enjoy food, games, and music.", "Some athletes swim very quickly.", "A red envelope is made of paper."], 0),
            ("Which sentence is an opinion supported by a reason?", ["Children's Day is on May 5 in Korea and Japan.", "I think family reunions are exciting because relatives share food and stories.", "Some festivals include dancing and music."], 1),
        ],
        "writing_title": "Write about an event you enjoyed.",
        "writing_tip": "Use a time marker such as Monday, last weekend, or last night. Include adjectives ending in -ed and -ing.",
        "model": "Last weekend, I went to a fair. In the morning, I saw the pumpkin competition. The winner was amazing. It weighed 225 kilograms! After lunch, I saw the donkey races. I was excited. My favorite donkey won the race.",
        "frames": ["Last ___, I went to ___.", "In the morning / afternoon, I saw ___.", "The ___ was amazing / exciting because ___.", "I felt excited / surprised when ___."],
        "can_do": ["name ways people have fun", "separate facts from opinions", "use -ed and -ing adjectives", "write about an event on paper"],
    },
    {
        "number": 2,
        "title": "The Red Rubber Ball",
        "goal": "Follow a traveling ball, find the main idea, and describe games with gerunds.",
        "words": [
            ("kick", "game-actions"), ("tag", "game-actions"),
            ("skip", "game-actions"), ("bounce", "game-actions"),
            ("drop", "game-actions"), ("plain", "land-water"),
            ("lake", "land-water"), ("canyon", "land-water"),
            ("cliff", "land-water"), ("stream", "land-water"),
        ],
        "word_groups": [
            ("game-actions", "Game Actions", "Things children can do while playing."),
            ("land-water", "Land and Water", "Places the ball can travel over or through."),
        ],
        "phrases": ["from tree to tree", "hunt for", "creep through", "a long way from", "the way home"],
        "skill_title": "Find the Main Idea",
        "skill_text": "The main idea tells what a reading is mostly about. It is often stated in the first sentence of a paragraph.",
        "skill_examples": [
            ("Ask", "What is this paragraph mostly about?"),
            ("Check", "Do the other sentences give details about that idea?"),
        ],
        "reading_points": [
            "Carlos kicks his red rubber ball so hard that it flies high like a shooting star.",
            "Children in different places play games with the ball.",
            "The ball travels over land and water, a long way from Carlos.",
            "Carlos has friends all over the world, even before he meets them.",
        ],
        "retell_steps": [
            ("Carlos", "On Antuco Mountain, Carlos kicks the red rubber ball high into the sky."),
            ("Ashanti", "Ashanti catches the ball during Da Ga and bounces it away."),
            ("Hyo", "The ball reaches Hyo during Omok, and he throws it into the sky."),
            ("Maria", "Maria finds the ball during La Thunkuna, then tosses and kicks it."),
            ("Back to Carlos", "The ball crosses lakes, canyons, and streams before Carlos catches it."),
        ],
        "retell_words": ["Carlos", "red rubber ball", "flies", "games", "friends"],
        "retell_story": "Carlos's red rubber ball travels around the world and connects children through their games.",
        "retell_big_question": "How can games connect children around the world?",
        "mind_map_alt": "The Red Rubber Ball chronological reading-retell mind map",
        "mind_map_caption": "Follow the red ball clockwise from Carlos through three games and back to Carlos.",
        "mind_map_help": [
            ("1 Start in the center", "Say the big idea: one ball connects children through play."),
            ("2 Follow the red ball", "Move clockwise from Carlos to Ashanti, Hyo, Maria, and back to Carlos."),
            ("3 Name each game", "Say Da Ga, Omok, and La Thunkuna, and tell what each child does."),
            ("4 Finish with the idea", "Explain that Carlos has friends all over the world."),
        ],
        "retell_starters": [
            "Carlos starts the story by...",
            "First, the ball reaches...",
            "Next,...",
            "After that,...",
            "Finally, the ball...",
            "The story shows that...",
        ],
        "retell_model": "Carlos starts the story by kicking his red rubber ball high into the sky. First, the ball reaches Ashanti, who catches it during Da Ga and bounces it away. Next, Hyo finds it while playing Omok and throws it into the sky. After that, Maria finds it during La Thunkuna, then tosses and kicks it. Finally, the ball flies over lakes, canyons, and streams, and Carlos catches it. The story shows that games can connect children around the world.",
        "grammar_title": "Gerunds",
        "grammar_rules": [
            ("Noun job", "Add -ing to a verb to make a gerund. A gerund can act like a noun."),
            ("Subject", "A gerund can be the subject: Playing this game is lots of fun."),
            ("Object", "A gerund can be the object: Children enjoy playing games together."),
            ("After expressions", "Use gerunds after enjoy, like, love, good at, and interested in."),
        ],
        "grammar_patterns": [
            ("Make a gerund", "verb + -ing", "play becomes playing"),
            ("As the subject", "gerund phrase + verb", "Playing Da Ga is fun."),
            ("After a verb", "enjoy / like / love + gerund", "Ashanti enjoys playing games."),
            ("After a preposition", "preposition + gerund", "Hyo is good at thinking."),
        ],
        "grammar_examples": [
            "Kicking the ball starts its journey.",
            "Ashanti likes playing Da Ga.",
            "Hyo is good at planning his move.",
            "Maria enjoys jumping through the boxes.",
        ],
        "grammar_watch_out": "After enjoy and after prepositions such as at and in, use the -ing form, not the base verb: She enjoys playing. He is good at thinking.",
        "grammar_practice": [
            ("___ soccer is fun.", ["Play", "Playing", "Played"], 1),
            ("Ashanti enjoys ___ games.", ["play", "playing", "played"], 1),
            ("Hyo is good at ___.", ["think", "thinking", "thought"], 1),
            ("Which sentence uses a gerund as the subject?", ["Bouncing the ball is fun.", "The ball is bouncing.", "Bounce the ball."], 0),
        ],
        "expression": "Spelling: work → working; take → taking; cut → cutting; lie → lying.",
        "questions": [
            ("Which statement best expresses the main idea of the whole story?", ["A red ball travels through many games and connects children around the world.", "Carlos is the only child who knows how to play with a ball.", "Every game in the world follows the same rules."], 0),
            ("Why does the author describe several games in different countries?", ["To compare the children's ages only", "To show different ways children play and continue the ball's journey", "To explain how rubber balls are manufactured"], 1),
            ("The paragraph about Hyo mainly explains ___.", ["how the ball interrupts a stone game and begins another part of its trip", "why Hyo refuses to play any game", "how Carlos sends a package by mail"], 0),
            ("Which sentence correctly uses a gerund as the subject?", ["To play outdoor is fun.", "Played outdoors is fun.", "Playing outdoors is fun."], 2),
            ("Complete the question and answer: '___ does Ashanti play Da Ga?' 'With her friends.'", ["Why", "Who", "Where"], 1),
            ("What can readers infer from the ball returning to Carlos at the end?", ["The connected episodes make the world feel smaller and friendlier.", "The ball never leaves Antuco Mountain.", "The other children dislike Carlos's game."], 0),
        ],
        "writing_title": "Write about how you have fun.",
        "writing_tip": "Use gerunds and questions with who, what, where, when, or why.",
        "model": "What do I do for fun? I enjoy hiking with my family. We wear sneakers and carry backpacks with water. Where do we go? Sometimes we go hiking in the mountains. My favorite hike is to the lake. Why? We can go swimming in the lake.",
        "frames": ["What do I do for fun? I enjoy ___.", "Who goes with me? ___ goes with me.", "Where do we go? We go to ___.", "Why do I like it? I like it because ___."],
        "can_do": ["use game and landform words", "find a paragraph's main idea", "use gerunds as nouns", "write about having fun on paper"],
    },
    {
        "number": 3,
        "title": "Letters to a Friend",
        "goal": "Put events in order and use can, can't, could, and couldn't to describe life in a new place.",
        "words": [
            ("packing", "new-home"), ("moving", "new-home"),
            ("meeting neighbors", "new-home"), ("shopping", "new-home"),
            ("ice skating", "seasonal-activities"), ("fishing", "seasonal-activities"),
            ("raking leaves", "seasonal-activities"), ("dancing", "seasonal-activities"),
            ("throwing snowballs", "seasonal-activities"), ("sledding", "seasonal-activities"),
        ],
        "word_groups": [
            ("new-home", "Starting Somewhere New", "Things people do when they move to a new place."),
            ("seasonal-activities", "Activities Through the Seasons", "Things friends do in different seasons."),
        ],
        "phrases": ["hard work", "rake leaves", "elementary school", "go back to", "make friends", "summer camp"],
        "skill_title": "Sequence of Events",
        "skill_text": "As you read a story, notice the order in which things happen. Time words and changing seasons can show the sequence.",
        "skill_examples": [
            ("First", "The family packs its boxes."),
            ("Then", "The family moves to a new home."),
        ],
        "reading_points": [
            "Moving is hard work, and meeting neighbors is not easy at first.",
            "School starts in September, and the weather gets colder.",
            "The friends rake leaves, throw snowballs, go sledding, and skate on a lake.",
            "By summer, the writer has made friends and is ready for summer camp.",
        ],
        "retell_steps": [
            ("Move", "Pack the boxes and arrive in the new town."),
            ("Autumn", "Start school, meet neighbors, and rake leaves."),
            ("Winter", "Throw snowballs, go sledding, and try ice skating."),
            ("Summer", "Make good friends and prepare for summer camp."),
        ],
        "retell_words": ["first", "then", "in winter", "later", "by summer"],
        "retell_story": "A child moves to a new town, experiences the seasons, and slowly makes new friends.",
        "retell_big_question": "How can a new place begin to feel like home?",
        "retell_model": "First, the family packs its boxes and moves to a new town. Then school starts, and the writer meets neighbors and rakes leaves with new friends. In winter, the friends throw snowballs, go sledding, and try ice skating. Later, the weather becomes warmer. By summer, the writer has made good friends and is ready for summer camp.",
        "mind_map_alt": "Letters to a Friend chronological reading-retell mind map",
        "mind_map_caption": "Follow Sati's letters clockwise from July to June and notice how her feelings change.",
        "grammar_title": "Can: statements and yes / no questions",
        "grammar_rules": [
            ("Affirmative", "Use can + base verb: I can help. She can skate."),
            ("Negative", "Put not after can: I cannot help. / I can't help."),
            ("Question", "Move can before the subject: Can you help pack this box?"),
            ("Past ability", "Use could / couldn't for ability in the past."),
        ],
        "grammar_patterns": [
            ("Present ability", "subject + can + base verb", "Maria can skate."),
            ("Present negative", "subject + can't + base verb", "I can't ski here."),
            ("Yes / no question", "Can + subject + base verb?", "Can you help?"),
            ("Past ability", "subject + could / couldn't + base verb", "We could fish."),
        ],
        "grammar_examples": [
            "I can meet my new neighbors.",
            "She can't go sledding in summer.",
            "Could you skate last winter?",
            "We couldn't ski, but we could fish.",
        ],
        "grammar_watch_out": "Never add -s or to after can or could. Say She can skate, not She can skates or She can to skate.",
        "grammar_practice": [
            ("She can ___ leaves.", ["rake", "rakes", "raking"], 0),
            ("___ you help pack?", ["Do", "Can", "Are"], 1),
            ("Last winter, we ___ skate.", ["can", "could", "are"], 1),
            ("I ___ ski, but I could fish.", ["couldn't", "can't not", "didn't could"], 0),
        ],
        "expression": "Use but to join contrasting ideas: We couldn't go skiing, but we could go fishing.",
        "questions": [
            ("Which sequence correctly follows Sati's letters?", ["unpacking → colder weather → snow activities → summer-camp plans", "snow activities → unpacking → summer camp → falling leaves", "summer camp → moving → school problems → winter"], 0),
            ("Which detail best shows that Sati's feelings change over time?", ["She keeps writing the date on every letter.", "She first feels lonely, but later says she has made good friends.", "Her father works at a hospital."], 1),
            ("Why is the January letter important to the sequence?", ["It shows Sati beginning to enjoy winter activities with friends.", "It explains why the family moves away from Minnesota.", "It introduces Nisha as a new classmate."], 0),
            ("Which sentence correctly contrasts two past abilities?", ["We couldn't ski, but we could fish.", "We can't skied, but we can fished.", "We couldn't to ski, but could fishing."], 0),
            ("Which question correctly asks about present ability?", ["Can Emily skate on the lake?", "Does Emily can skate on the lake?", "Can Emily skates on the lake?"], 0),
            ("What is the best conclusion from the final letter?", ["New places remain difficult forever.", "Trying new activities and meeting people help Sati feel at home.", "Warm weather makes friendship unnecessary."], 1),
        ],
        "writing_title": "Write about why people move to your town.",
        "writing_tip": "Use can, can't, could, or couldn't. Use but to combine contrasting sentences.",
        "model": "Now I live in Morrisville, but I lived in Elmford before. People move to Morrisville because it is beautiful. It is in the mountains, so you can go skiing and mountain climbing. In Elmford we couldn't go skiing, but we could go fishing in the lake. Morrisville has a very good university, but it doesn't have a good hospital.",
        "frames": ["Now I live in ___, but I lived in ___ before.", "People move here because ___.", "Here you can ___, but you can't ___.", "Before, we could ___, but we couldn't ___."],
        "can_do": ["name activities in a new town", "retell events in sequence", "use can, can't, could, and couldn't", "write reasons people move on paper"],
    },
    {
        "number": 4,
        "title": "Moving from Here … to There!",
        "goal": "Use details to explain why people move and describe real results with if and when.",
        "words": [
            ("country", "places-to-live"), ("suburb", "places-to-live"),
            ("rural area", "places-to-live"), ("urban area", "places-to-live"),
            ("shopping mall", "community-places"), ("university", "community-places"),
            ("hospital", "community-places"), ("factory", "community-places"),
            ("clinic", "community-places"), ("zoo", "community-places"),
        ],
        "word_groups": [
            ("places-to-live", "Places to Live", "Areas where people make their homes."),
            ("community-places", "Community Places", "Buildings and places people use for work, study, health, or fun."),
        ],
        "phrases": ["look around", "come from", "find jobs", "a quarter of", "a better way of life"],
        "skill_title": "Find Supporting Details",
        "skill_text": "The main idea is the most important point in a text. Details explain, prove, or give examples of that main idea.",
        "skill_examples": [
            ("Main idea", "People move to find new experiences and a better life."),
            ("Detail", "Some people move to cities to find jobs."),
        ],
        "reading_points": [
            "People may move from rural areas, nearby towns, or other countries.",
            "Cities can offer jobs, universities, hospitals, factories, clinics, malls, and zoos.",
            "Families with young children may choose suburbs because they have more space.",
            "Students and older people may move for education, experiences, or better weather.",
        ],
        "retell_steps": [
            ("Where", "Name the places people move from and to."),
            ("Work", "Explain how jobs can lead people to a new city."),
            ("Life", "Compare urban, suburban, and rural communities."),
            ("Reasons", "Finish with education, weather, family, or new experiences."),
        ],
        "retell_words": ["rural area", "city", "jobs", "suburb", "better life"],
        "retell_story": "People move from rural areas, towns, and other countries to find work, education, services, and a better life.",
        "retell_big_question": "Why do people move from one place to another?",
        "retell_model": "People move from many places to build a better life. Some leave rural areas or small towns because cities have jobs, universities, hospitals, factories, clinics, malls, and zoos. Families with young children may choose suburbs because they want more space. Students may move for education, and older people may move for better weather. People choose a new place for work, family, services, or new experiences.",
        "mind_map_alt": "Moving from Here to There reading-retell mind map with three reasons people move",
        "mind_map_caption": "Use the three branches—jobs, services, and new experiences—to explain why people move.",
        "grammar_title": "Present real conditionals",
        "grammar_rules": [
            ("Use", "Use a present real conditional for a result that happens when something else happens."),
            ("Form", "Use if or when + simple present, then simple present."),
            ("First clause", "When the if / when clause comes first, put a comma after it."),
            ("Second clause", "When the if / when clause comes second, do not use a comma."),
        ],
        "grammar_patterns": [
            ("If first", "If + simple present, simple present.", "If people find jobs, they move."),
            ("When first", "When + simple present, simple present.", "When cities grow, services grow."),
            ("Result first", "simple present + if / when + simple present", "People move if they find work."),
            ("Meaning", "condition leads to a usual result", "If a town has a hospital, people get care."),
        ],
        "grammar_examples": [
            "If families need work, they move to urban areas.",
            "When people move to a suburb, they may travel to the city.",
            "A community grows if new factories open.",
            "People visit a clinic when they need medical help.",
        ],
        "grammar_watch_out": "Use the simple present to talk about a usual or real result. Do not put will in both clauses of a present real conditional.",
        "grammar_practice": [
            ("If people ___ jobs, they move.", ["find", "found", "will find"], 0),
            ("When a city grows, it ___ more services.", ["needs", "needed", "will needing"], 0),
            ("Choose the sentence with the comma in the correct place.", ["If people find work, they move.", "People move, if they find work.", "If, people find work they move."], 0),
            ("People visit a clinic ___ they need help.", ["when", "yesterday", "but"], 0),
        ],
        "expression": "If you use a round balloon, you get a round piñata. You get a round piñata if you use a round balloon.",
        "questions": [
            ("Which detail best supports the idea that good services attract families?", ["Suburbs may have schools, hospitals, clinics, shops, and parks.", "Some people pack their belongings in boxes.", "Cities can be shown on maps."], 0),
            ("Which sentence states a main reason rather than one example?", ["One family moved from London to a suburb.", "People move to find jobs and a better life.", "A girl lives in an apartment in Chengdu."], 1),
            ("A town opens a university and a modern hospital. Which outcome best follows the reading?", ["If the town has better services, more people may move there.", "If the town had services, nobody moves there.", "People move there unless it has jobs or schools."], 0),
            ("Which conditional sentence is punctuated correctly?", ["If people find work they, move to the city.", "People, move to the city if they find work.", "If people find work, they move to the city."], 2),
            ("Why does the author include short stories from different families?", ["To provide evidence for the three main reasons people move", "To prove that every move is easy", "To replace the article's main ideas"], 0),
            ("Which summary combines the article's main points?", ["People move only from villages to cities for jobs.", "People may move for work, better services, or new experiences.", "People move because every suburb has warmer weather."], 1),
        ],
        "writing_title": "Write about a place you or a friend might like to move to.",
        "writing_tip": "Use if or when to describe life there. Use complete sentences with because to give reasons.",
        "model": "Kemal and his family live in Morocco. If his father gets a new job, the family might pack their belongings and move. They can move to my town in the U.K. I live near London. Kemal's father is a doctor. They might like my town because the hospitals are very good. If they stay in the U.K., we can spend time together in London.",
        "frames": ["___ lives in ___ now.", "If ___, the family might move to ___.", "They might like it because ___.", "If they stay there, they can ___."],
        "can_do": ["name types of communities and places", "connect details to a main idea", "use if and when conditionals", "write reasons for moving on paper"],
    },
    {
        "number": 5,
        "title": "Three Poets",
        "goal": "Find a poem's theme and use the past continuous to describe a scene.",
        "words": [
            ("ladybug", "insects"), ("cricket", "insects"),
            ("grasshopper", "insects"), ("beetle", "insects"),
            ("katydid", "insects"), ("bee", "insects"),
            ("butterfly", "insects"), ("thicket", "other-poem-words"),
            ("kangaroo", "other-poem-words"), ("raisin", "other-poem-words"),
        ],
        "word_groups": [
            ("insects", "Insects", "Small creatures named in the poems."),
            ("other-poem-words", "Other Poem Words", "A place, an animal, and a food word from the poems."),
        ],
        "phrases": ["share what they see", "read aloud", "award-winning", "be creative", "get along"],
        "skill_title": "Find the Theme",
        "skill_text": "The theme is the most important idea the writer wants readers to understand. Think about what the poet says and how the poem makes you feel.",
        "skill_examples": [
            ("Notice", "Look for repeated ideas, feelings, and images."),
            ("Explain", "State the theme as a complete idea, not just one topic word."),
        ],
        "reading_points": [
            "Poets share what they see and help readers feel joy, sadness, surprise, or wonder.",
            "Michael Rosen writes and reads poetry aloud with his children.",
            "Aileen Fisher wrote about nature and encouraged children to be creative.",
            "Robert Louis Stevenson wrote about childhood scenes and experiences.",
        ],
        "retell_steps": [
            ("Purpose", "Explain why people write poems."),
            ("Poet one", "Describe Michael Rosen and the ideas in his poetry."),
            ("Poet two", "Connect Aileen Fisher's poetry to nature and creativity."),
            ("Poet three", "Describe Robert Louis Stevenson and a childhood scene."),
        ],
        "retell_words": ["feelings", "Michael Rosen", "Aileen Fisher", "nature", "Robert Louis Stevenson"],
        "retell_story": "Three poets use poems to share feelings, nature, creativity, and memories of childhood.",
        "retell_big_question": "How do poets help us see and feel the world in new ways?",
        "retell_model": "Poets share what they see and help readers feel joy, sadness, surprise, or wonder. Michael Rosen writes and reads poetry aloud with his children. Aileen Fisher writes about nature and encourages children to be creative. Robert Louis Stevenson writes about childhood scenes and experiences. Together, the three poets help readers notice the world and think about their own feelings.",
        "mind_map_alt": "Three Poets reading-retell mind map with Michael Rosen, Aileen Fisher, and Robert Louis Stevenson",
        "mind_map_caption": "Use the three poet branches to retell what each poet notices, enjoys, and writes about.",
        "grammar_title": "Past continuous",
        "grammar_rules": [
            ("Use", "Use the past continuous for an action happening at a certain time in the past."),
            ("Affirmative", "Use was / were + verb-ing: The butterfly was flying."),
            ("Negative", "Use wasn't / weren't + verb-ing: The birds weren't singing."),
            ("Questions", "Move was / were before the subject: Were they looking? Yes, they were."),
        ],
        "grammar_patterns": [
            ("Affirmative", "subject + was / were + verb-ing", "The butterfly was flying."),
            ("Negative", "subject + wasn't / weren't + verb-ing", "The birds weren't singing."),
            ("Question", "Was / Were + subject + verb-ing?", "Were they looking?"),
            ("Short answer", "Yes, subject + was / were.", "Yes, they were."),
        ],
        "grammar_examples": [
            "A ladybug was crawling on a leaf.",
            "The bees were flying near the flowers.",
            "The cricket wasn't making a sound.",
            "Were the children reading the poem?",
        ],
        "grammar_watch_out": "Use was with I, he, she, it, or one thing. Use were with you, we, they, or plural nouns. Always use the -ing form after was or were.",
        "grammar_practice": [
            ("The butterfly ___ flying.", ["was", "were", "did"], 0),
            ("The bees ___ buzzing.", ["was", "were", "is"], 1),
            ("Choose the correct question.", ["Were they looking?", "Did they were looking?", "They were looking?"], 0),
            ("The birds weren't ___.", ["sing", "singing", "sang"], 1),
        ],
        "expression": "Spelling: work → working; take → taking; cut → cutting; lie → lying.",
        "questions": [
            ("What idea connects all three poets in the reading?", ["Poets notice ordinary things and use imagination to help readers see or feel them differently.", "Every poem must describe the same season.", "Poets should avoid writing about children or nature."], 0),
            ("Which detail best supports the theme of 'Bed in Summer'?", ["The speaker must go to bed while the bright summer day continues.", "The poet was born in Scotland.", "A bird is sitting in a tree."], 0),
            ("Why does Michael Rosen compare a moving raisin to a shooting star and a kangaroo?", ["To give the raisin scientific measurements", "To create lively pictures of how it moves", "To show that the raisin is a real animal"], 1),
            ("Which sentence correctly combines a longer action with a shorter event?", ["The butterfly flew while the child was opening the book yesterday.", "The butterfly was flying when it landed on a flower.", "The butterfly was flew when it landing."], 1),
            ("Which phrase uses natural adjective order?", ["a tiny bright green beetle", "a green tiny bright beetle", "a beetle green and tiny bright"], 0),
            ("A poem lists impossible colors for the sky, grass, and sun. What can the reader infer?", ["The poet is inviting readers to imagine and create freely.", "The poet has forgotten every real color.", "The poem is giving directions for a science test."], 0),
        ],
        "writing_title": "Write about something you would like to describe in a poem.",
        "writing_tip": "Use adjectives in the correct order and use the past continuous to describe actions.",
        "model": "A beautiful butterfly was flying in the garden. It had big blue wings with small yellow spots. It landed on a big red flower. It looked up at the sun, and then it flew away.",
        "frames": ["A beautiful ___ was ___-ing in ___.", "It had a big / small ___ with ___.", "It was ___-ing when ___.", "It looked / sounded / felt ___."],
        "can_do": ["use insect and nature words", "explain a poem's theme", "use the past continuous", "describe a poetic scene on paper"],
    },
]


CSS = r"""
@import url('https://fonts.loli.net/css2?family=Baloo+2:wght@600;700;800;900&family=Nunito:wght@700;800;900&display=swap');
:root{--blue:#7bd5df;--blue-deep:#23899a;--pink:#f8b7d0;--green:#58cc02;--red:#ff4b4b;--yellow:#ffce59;--ink:#4b4b4b;--muted:#68727a;--line:#e5e5e5;--paper:#fff;--wash:#fffaf8;--radius:18px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-behavior:smooth}body{margin:0;background:var(--wash);color:var(--ink);font-family:'Nunito','Baloo 2','PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.6}button,a{font:inherit}.page{width:min(100%,900px);margin:auto;padding:calc(18px + env(safe-area-inset-top)) max(16px,env(safe-area-inset-right)) calc(56px + env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left))}.topbar{display:flex;justify-content:space-between;gap:12px;margin-bottom:14px}.topbar a,.footer-nav a{min-height:48px;display:inline-flex;align-items:center;justify-content:center;padding:10px 16px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff;color:var(--ink);font-weight:900;text-decoration:none}.hero,.summary{position:relative;overflow:hidden;padding:30px;border:2px solid #57bcc8;border-bottom-width:5px;border-radius:26px;background:var(--blue);color:#fff}.eyebrow{margin:0 0 4px;font-size:14px;font-weight:900;letter-spacing:.1em;text-transform:uppercase}.hero h1,.summary h2{margin:0;font-family:'Baloo 2',sans-serif;font-size:clamp(34px,7vw,54px);font-weight:900;line-height:1.08;text-shadow:3px 3px 0 rgba(75,75,75,.55)}.hero .unit-title{margin:10px 0 0;font-size:clamp(20px,4vw,28px);font-weight:900}.hero .goal{max-width:720px;margin:16px 0 0;color:#fff;font-weight:800}.map{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0}.map a{min-height:58px;display:grid;place-items:center;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff;color:var(--ink);font-weight:900;text-decoration:none}.map a:nth-child(2){border-color:#f2cfda}.map a:nth-child(3){border-color:#f1d166}.map a:nth-child(4){border-color:#9ddb78}.section{padding:30px 0}.section h2{margin:0;font-family:'Baloo 2',sans-serif;font-size:clamp(28px,5vw,38px);font-weight:900;line-height:1.16}.purpose{display:inline-block;margin:12px 0 4px;padding:9px 16px;border:2px solid rgba(255,255,255,.7);border-bottom-width:4px;border-radius:999px;background:var(--pink);color:#fff;font-weight:900}.card{margin-top:16px;padding:20px;border:2px solid var(--line);border-bottom-width:4px;border-radius:var(--radius);background:var(--paper)}.card h3{margin:0 0 8px;font-size:20px}.vocab-figure{margin:16px 0 0;padding:10px;border:2px solid var(--line);border-bottom-width:4px;border-radius:20px;background:#fff}.vocab-figure img{display:block;width:100%;height:auto;border-radius:12px}.vocab-figure figcaption{margin-top:8px;color:var(--muted);font-size:13px;font-weight:800;text-align:center}.word-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:16px}.word-card{min-height:74px;padding:12px 16px;border:2px solid #c9e8ec;border-bottom-width:4px;border-radius:16px;background:#fff;text-align:left;color:var(--ink);cursor:pointer}.word-card strong,.word-card span{display:block}.word-card strong{font-size:18px}.word-card span{color:var(--muted);font-weight:800}.word-card:focus-visible,.choice:focus-visible,.topbar a:focus-visible,.map a:focus-visible,.footer-nav a:focus-visible{outline:4px solid var(--yellow);outline-offset:2px}.word-card.open{border-color:var(--pink);background:#fff5f8}.phrase-row,.keyword-row{display:flex;flex-wrap:wrap;gap:9px;margin-top:14px}.chip{padding:8px 12px;border:2px solid var(--line);border-radius:999px;background:#fff;font-weight:900}.skill-grid,.rule-grid,.step-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:16px}.mini-card,.rule,.step{padding:16px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}.mini-card strong,.rule strong,.step strong{display:block;color:var(--blue-deep);font-size:17px}.point-list{margin:12px 0 0;padding-left:24px}.point-list li+li{margin-top:8px}.step b{display:inline-grid;width:34px;height:34px;margin-bottom:8px;place-items:center;border-radius:50%;background:var(--yellow);color:#755500}.example{padding:16px;border-left:6px solid var(--blue);border-radius:12px;background:#f0fbfc;font-weight:800}.expression{border-color:#f0d37a;background:#fffbea}.quiz{display:grid;gap:14px;margin-top:16px}.question{padding:18px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}.question p{margin:0 0 10px;font-weight:900}.choices{display:grid;gap:9px}.choice{min-height:48px;padding:10px 13px;border:2px solid var(--line);border-bottom-width:4px;border-radius:14px;background:#fff;color:var(--ink);text-align:left;font-weight:800;cursor:pointer}.choice.selected{border-color:#e9a7c0;background:#fff0f5}.question.good{border-color:var(--green)}.question.bad{border-color:var(--red)}.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.action{min-height:50px;padding:10px 18px;border:2px solid #329ba8;border-bottom-width:4px;border-radius:16px;background:var(--blue);color:#fff;font-weight:900;cursor:pointer}.action.secondary{border-color:#c8c8c8;background:#fff;color:var(--ink)}.action:active,.choice:active,.word-card:active{transform:translateY(2px);border-bottom-width:2px}.report{min-height:28px;margin:12px 0 0;font-weight:900}.model{border-color:#b9dde2;background:#f5fcfd}.frames{display:grid;gap:10px;margin-top:14px}.frame{padding:12px 14px;border:2px dashed #d8b1c1;border-radius:14px;background:#fff}.paper-note{border-color:var(--green);background:#f5fff0}.summary{margin-top:16px}.summary .purpose{background:rgba(255,255,255,.5)}.check-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:16px}.check-item{padding:14px;border:2px solid rgba(255,255,255,.75);border-radius:16px;background:rgba(255,255,255,.22);font-weight:900}.footer-nav{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;margin-top:22px}.source-note{margin:20px 0 0;color:var(--muted);font-size:13px;text-align:center}@media(pointer:coarse){body{font-size:18px}}@media(max-width:700px){.word-grid,.skill-grid,.rule-grid,.step-grid,.check-grid{grid-template-columns:1fr}.section{padding:24px 0}.hero,.summary{padding:24px}}@media(max-width:480px){.map{grid-template-columns:1fr 1fr}.page{overflow:hidden}.topbar{align-items:stretch}.topbar a{padding:8px 11px}.hero h1,.summary h2{font-size:32px}.card{padding:16px}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
/* OD1/OD2 shared typography and complete vocabulary activity */
:root{--body-font:'Nunito','Baloo 2','PingFang SC','Microsoft YaHei',sans-serif;--display-font:'Baloo 2',sans-serif;--green-deep:#2e8b00;--red-deep:#c91818}
body{font-family:var(--body-font);font-size:17px;line-height:1.6}
.hero h1,.summary h2,.section h2{font-family:var(--display-font);font-weight:900}
.hero .goal,.card h3,.mini-card strong,.rule strong,.step strong{font-weight:900}
.card p,.card li,.mini-card span,.rule span,.step span,.frame{font-family:var(--body-font);font-size:15px;font-weight:800;line-height:1.6}
.point-list{font-size:15px;font-weight:800;line-height:1.6}
.source-note{font-weight:700}
.vocab-activity{padding:20px}
.sort-label{margin:0 0 12px;color:var(--muted)}
.bank{min-height:86px;display:flex;flex-wrap:wrap;gap:9px;align-items:flex-start;padding:12px;border:2px dashed #bdbdbd;border-radius:16px;background:#f7f7f7}
.zones{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:16px}
.zone{min-width:0;min-height:148px;padding:14px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}
.zone h3{margin:0;color:var(--blue-deep);font-size:18px;font-weight:900}
.zone small{display:block;margin:5px 0 10px;color:var(--muted);font-size:14px;font-weight:800;line-height:1.45}
.zone-items{min-height:58px;display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start}
.drag-chip{min-height:44px;display:inline-flex;align-items:center;justify-content:center;padding:8px 13px;border:2px solid var(--line);border-bottom-width:4px;border-radius:999px;background:#fff;color:var(--ink);font-family:var(--body-font);font-size:14px;font-weight:900;line-height:1.25;cursor:grab;user-select:none;touch-action:manipulation}
.drag-chip.dragging{opacity:.55}
.drag-chip.tap-selected{border-color:var(--blue);background:#e7fafd;color:var(--blue-deep);box-shadow:0 0 0 3px rgba(123,213,223,.3)}
.drop-zone.over,.drop-zone.tap-ready{border-color:var(--blue);background:#f0fbfc}
.drag-chip.good{border-color:var(--green);background:#eaffdc;color:var(--green-deep)}
.drag-chip.bad{border-color:var(--red);background:#ffe3e3;color:var(--red-deep)}
.vocab-report{padding:11px 14px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}
.drag-chip:focus-visible,.zone:focus-visible,.bank:focus-visible{outline:4px solid var(--yellow);outline-offset:2px}
.mind-map-figure img{display:block;width:auto;max-width:100%;max-height:760px;margin:0 auto;object-fit:contain}
.writing-figure{width:min(100%,640px);margin:12px auto 16px;padding:8px;border:2px solid var(--line);border-bottom-width:4px;border-radius:18px;background:#fff}
.writing-figure img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:11px}
.writing-figure figcaption{margin-top:7px;color:var(--muted);font-size:13px;font-weight:800;text-align:center}
.card h3.retell-subtitle{margin-top:18px}
.retell-model{border-color:#b9dde2;background:#f5fcfd}
.retell-overview{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:16px}
.retell-card{min-width:0;padding:16px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}
.retell-card strong{display:block;margin-bottom:6px;color:var(--blue-deep);font-size:18px;font-weight:900}
.retell-card p{margin:0}
.summary{margin-top:26px;padding:34px 24px;border:2px solid var(--line);border-bottom-width:6px;border-radius:24px;background:#7bd5df;color:var(--ink);text-align:center}
.summary h2{margin:0 0 18px;color:#fff;font-size:44px;line-height:1.1;text-shadow:4px 4px 0 var(--ink)}
.summary-lead{display:inline-block;max-width:100%;margin:0 0 16px;padding:10px 22px;border:2px solid rgba(255,255,255,.75);border-bottom-width:4px;border-radius:999px;background:rgba(255,255,255,.5);color:#fff;font-size:19px;font-weight:900}
.summary-check{margin:0 auto 18px;padding:13px 18px;border:2px solid rgba(255,255,255,.75);border-bottom-width:4px;border-radius:16px;background:rgba(255,255,255,.28);color:#fff;font-size:16px;font-weight:900;line-height:1.5}
.summary-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;text-align:left}
.summary-card{min-width:0;padding:14px 16px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff;color:var(--ink)}
.summary-card .h{margin-bottom:6px;font-size:18px;font-weight:900}
.summary-card p{margin:0;font-family:var(--body-font);font-size:15px;font-weight:800;line-height:1.6}
.summary-pills{display:flex;flex-wrap:wrap;gap:7px;margin-top:10px}
.summary-pill{display:inline-flex;padding:4px 9px;border:2px solid #e8bd3c;border-radius:999px;background:var(--yellow);color:var(--ink);font-size:13px;font-weight:900;line-height:1.25}
@media(pointer:coarse){.drag-chip{min-height:50px;font-size:15px;padding:9px 14px}.bank{min-height:104px}.zone-items{min-height:72px}}
@media(max-width:700px){.zones,.summary-grid,.retell-overview{grid-template-columns:1fr}}
@media(max-width:480px){.summary{padding:26px 14px}.summary h2{font-size:34px}.summary-lead{font-size:17px;border-radius:28px}.summary-check{font-size:15px}}
.grammar-pattern-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:16px}
.grammar-pattern{min-width:0;padding:16px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}
.grammar-pattern strong{display:block;color:var(--blue-deep);font-size:17px;font-weight:900}
.grammar-formula{margin:9px 0;padding:9px 11px;border-radius:11px;background:#eaf9fb;color:var(--ink);font-size:14px;font-weight:900;line-height:1.45}
.grammar-pattern p{margin:0}
.grammar-example-list{display:grid;gap:10px;margin-top:14px}
.grammar-sentence{display:flex;gap:10px;align-items:flex-start;padding:12px 14px;border:2px solid #d8edf0;border-radius:14px;background:#f7fdfe;font-size:15px;font-weight:800;line-height:1.6}
.grammar-sentence span{flex:0 0 auto;color:var(--green-deep);font-size:18px;font-weight:900}
.watch-out{border-color:#f0a0a0;background:#fff1f1}
.watch-out h3{color:var(--red-deep)}
.grammar-quiz{display:grid;gap:14px;margin-top:16px}
.grammar-question{padding:18px;border:2px solid var(--line);border-bottom-width:4px;border-radius:16px;background:#fff}
.grammar-question p{margin:0 0 10px;font-weight:900}
.grammar-choices{display:grid;gap:9px}
.grammar-choice{min-height:48px;padding:10px 13px;border:2px solid var(--line);border-bottom-width:4px;border-radius:14px;background:#fff;color:var(--ink);text-align:left;font-family:var(--body-font);font-weight:800;cursor:pointer}
.grammar-choice.selected{border-color:#e9a7c0;background:#fff0f5}
.grammar-question.good{border-color:var(--green)}
.grammar-question.bad{border-color:var(--red)}
.grammar-choice:focus-visible{outline:4px solid var(--yellow);outline-offset:2px}
.grammar-choice:active{transform:translateY(2px);border-bottom-width:2px}
.footer-nav{margin-top:32px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;min-width:0}
.footer-nav a{min-height:52px;padding:12px 22px;border-color:var(--line);border-radius:16px;background:#7bd5df;color:#fff;font-size:16px;font-weight:900}
.course-footer{margin-top:24px;color:var(--muted);font-size:14px;font-weight:700;text-align:center}
@media(max-width:700px){.grammar-pattern-grid{grid-template-columns:1fr}}
"""


JS = r"""
const vocabActivity=document.querySelector('[data-activity="vocab-sort"]');
if(vocabActivity){
  const vocabBank=vocabActivity.querySelector('#vocab-bank');
  const vocabChips=[...vocabActivity.querySelectorAll('.drag-chip')];
  const vocabDrops=[vocabBank,...vocabActivity.querySelectorAll('.zone')];
  const vocabReport=vocabActivity.querySelector('#vocabulary-report');
  let selectedVocab=null;
  let draggedVocabId='';

  const vocabBox=(drop)=>drop.classList.contains('zone')?drop.querySelector('.zone-items'):drop;
  const vocabZone=(chip)=>chip.parentElement.closest('[data-zone]').dataset.zone;
  const clearVocabMarks=()=>vocabChips.forEach((chip)=>chip.classList.remove('good','bad'));
  const clearVocabSelection=()=>{
    vocabChips.forEach((chip)=>{chip.classList.remove('tap-selected');chip.setAttribute('aria-pressed','false');});
    vocabDrops.forEach((drop)=>drop.classList.remove('tap-ready','over'));
    selectedVocab=null;
  };
  const updateVocabReport=()=>{
    const done=vocabChips.filter((chip)=>vocabZone(chip)!=='bank').length;
    vocabReport.textContent=`Words left: ${vocabChips.length-done} (done ${done} / ${vocabChips.length})`;
  };
  const moveVocab=(chip,drop)=>{
    vocabBox(drop).appendChild(chip);
    clearVocabMarks();
    updateVocabReport();
    clearVocabSelection();
  };
  const selectVocab=(chip)=>{
    if(selectedVocab===chip){clearVocabSelection();return;}
    clearVocabSelection();
    selectedVocab=chip;
    chip.classList.add('tap-selected');
    chip.setAttribute('aria-pressed','true');
    vocabDrops.forEach((drop)=>drop.classList.add('tap-ready'));
  };

  vocabChips.forEach((chip)=>{
    chip.addEventListener('dragstart',(event)=>{
      draggedVocabId=chip.dataset.id;
      chip.classList.add('dragging');
      event.dataTransfer.effectAllowed='move';
      event.dataTransfer.setData('text/plain',draggedVocabId);
    });
    chip.addEventListener('dragend',()=>chip.classList.remove('dragging'));
  });
  vocabDrops.forEach((drop)=>{
    drop.addEventListener('dragover',(event)=>event.preventDefault());
    drop.addEventListener('dragenter',()=>drop.classList.add('over'));
    drop.addEventListener('dragleave',(event)=>{if(!drop.contains(event.relatedTarget))drop.classList.remove('over');});
    drop.addEventListener('drop',(event)=>{
      event.preventDefault();
      const id=event.dataTransfer.getData('text/plain')||draggedVocabId;
      const chip=vocabChips.find((item)=>item.dataset.id===id);
      if(chip)moveVocab(chip,drop);
    });
  });
  vocabActivity.addEventListener('click',(event)=>{
    const chip=event.target.closest('.drag-chip');
    if(chip){selectVocab(chip);return;}
    const drop=event.target.closest('.drop-zone');
    if(drop&&selectedVocab){moveVocab(selectedVocab,drop);}
  });
  vocabActivity.addEventListener('keydown',(event)=>{
    if(event.key!=='Enter'&&event.key!==' ')return;
    const chip=event.target.closest('.drag-chip');
    const drop=event.target.closest('.drop-zone');
    if(chip){event.preventDefault();selectVocab(chip);}
    else if(drop&&selectedVocab){event.preventDefault();moveVocab(selectedVocab,drop);}
  });
  vocabActivity.querySelector('#check-vocabulary').addEventListener('click',()=>{
    let correct=0;
    vocabChips.forEach((chip)=>{
      const ok=vocabZone(chip)===chip.dataset.target;
      chip.classList.toggle('good',ok);
      chip.classList.toggle('bad',!ok);
      if(ok)correct++;
    });
    vocabReport.textContent=correct===vocabChips.length
      ?`Check result: ${correct} / ${vocabChips.length}, all correct!`
      :`Check result: ${correct} / ${vocabChips.length} (${vocabChips.length-correct} still need a change)`;
    clearVocabSelection();
  });
  vocabActivity.querySelector('#reset-vocabulary').addEventListener('click',()=>{
    clearVocabSelection();
    clearVocabMarks();
    [...vocabChips].sort(()=>Math.random()-.5).forEach((chip)=>vocabBank.appendChild(chip));
    updateVocabReport();
  });
  updateVocabReport();
}

const grammarActivity=document.querySelector('[data-activity="grammar-practice"]');
if(grammarActivity){
  const grammarQuestions=[...grammarActivity.querySelectorAll('.grammar-question')];
  const grammarReport=grammarActivity.querySelector('#grammar-report');

  grammarQuestions.forEach((question)=>{
    question.querySelectorAll('.grammar-choice').forEach((button)=>{
      button.addEventListener('click',()=>{
        question.querySelectorAll('.grammar-choice').forEach((item)=>{
          item.classList.remove('selected');
          item.setAttribute('aria-pressed','false');
        });
        button.classList.add('selected');
        button.setAttribute('aria-pressed','true');
        question.classList.remove('good','bad');
      });
    });
  });

  grammarActivity.querySelector('#check-grammar').addEventListener('click',()=>{
    let correct=0;
    let answered=0;
    grammarQuestions.forEach((question)=>{
      const selected=question.querySelector('.grammar-choice.selected');
      question.classList.remove('good','bad');
      if(!selected)return;
      answered+=1;
      const isCorrect=Number(selected.dataset.choice)===Number(question.dataset.answer);
      question.classList.add(isCorrect?'good':'bad');
      if(isCorrect)correct+=1;
    });
    if(answered<grammarQuestions.length){
      grammarReport.textContent=`Answer all ${grammarQuestions.length} questions before checking.`;
    }else if(correct===grammarQuestions.length){
      grammarReport.textContent=`Excellent! ${correct}/${grammarQuestions.length} correct.`;
    }else{
      grammarReport.textContent=`You have ${correct}/${grammarQuestions.length} correct. Check the red cards and try again.`;
    }
  });

  grammarActivity.querySelector('#reset-grammar').addEventListener('click',()=>{
    grammarQuestions.forEach((question)=>{
      question.classList.remove('good','bad');
      question.querySelectorAll('.grammar-choice').forEach((item)=>{
        item.classList.remove('selected');
        item.setAttribute('aria-pressed','false');
      });
    });
    grammarReport.textContent='Choose one answer for each question.';
  });
}

const questions=[...document.querySelectorAll('.question')];
questions.forEach((question)=>{
  question.querySelectorAll('.choice').forEach((button)=>{
    button.addEventListener('click',()=>{
      question.querySelectorAll('.choice').forEach((item)=>{
        item.classList.remove('selected');
        item.setAttribute('aria-pressed','false');
      });
      button.classList.add('selected');
      button.setAttribute('aria-pressed','true');
      question.classList.remove('good','bad');
    });
  });
});

const report=document.querySelector('#challenge-report');
document.querySelector('#check-challenge').addEventListener('click',()=>{
  let correct=0;
  let answered=0;
  questions.forEach((question)=>{
    const selected=question.querySelector('.choice.selected');
    question.classList.remove('good','bad');
    if(!selected){return;}
    answered+=1;
    if(Number(selected.dataset.choice)===Number(question.dataset.answer)){
      correct+=1;
      question.classList.add('good');
    }else{
      question.classList.add('bad');
    }
  });
  if(answered<questions.length){
    report.textContent=`Answer all ${questions.length} questions before checking.`;
  }else if(correct===questions.length){
    report.textContent=`Excellent! ${correct}/${questions.length} correct.`;
  }else{
    report.textContent=`You have ${correct}/${questions.length} correct. Check the red cards and try again.`;
  }
});

document.querySelector('#reset-challenge').addEventListener('click',()=>{
  questions.forEach((question)=>{
    question.classList.remove('good','bad');
    question.querySelectorAll('.choice').forEach((item)=>{
      item.classList.remove('selected');
      item.setAttribute('aria-pressed','false');
    });
  });
  report.textContent='Choose one answer for each question.';
});
"""


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def vocabulary_chips(words: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'<button class="drag-chip" type="button" draggable="true" data-id="v{index}" data-target="{esc(target)}" aria-pressed="false">{esc(word)}</button>'
        for index, (word, target) in enumerate(words, start=1)
    )


def vocabulary_zones(groups: list[tuple[str, str, str]]) -> str:
    return "\n".join(
        f'<div class="zone drop-zone" data-zone="{esc(target)}" role="button" tabindex="0"><h3>{esc(title)}</h3><small>{esc(hint)}</small><div class="zone-items"></div></div>'
        for target, title, hint in groups
    )


def chips(items: list[str]) -> str:
    return "".join(f'<span class="chip">{esc(item)}</span>' for item in items)


def mini_cards(items: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'<div class="mini-card"><strong>{esc(label)}</strong><span>{esc(text)}</span></div>'
        for label, text in items
    )


def reading_points(items: list[str]) -> str:
    return "\n".join(f"<li>{esc(item)}</li>" for item in items)


def retell_steps(items: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'<div class="step"><b>{index}</b><strong>{esc(label)}</strong><span>{esc(text)}</span></div>'
        for index, (label, text) in enumerate(items, start=1)
    )


def grammar_rules(items: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'<div class="rule"><strong>{esc(label)}</strong><span>{esc(text)}</span></div>'
        for label, text in items
    )


def grammar_patterns(items: list[tuple[str, str, str]]) -> str:
    return "\n".join(
        f'<article class="grammar-pattern"><strong>{esc(label)}</strong><div class="grammar-formula">{esc(formula)}</div><p>{esc(example)}</p></article>'
        for label, formula, example in items
    )


def grammar_examples(items: list[str]) -> str:
    return "\n".join(
        f'<div class="grammar-sentence"><span aria-hidden="true">&#10003;</span>{esc(item)}</div>'
        for item in items
    )


def grammar_practice(questions: list[tuple[str, list[str], int]]) -> str:
    blocks = []
    for index, (prompt, choices_list, answer) in enumerate(questions, start=1):
        choice_html = "\n".join(
            f'<button class="grammar-choice" type="button" data-choice="{choice_index}" aria-pressed="false">{esc(choice)}</button>'
            for choice_index, choice in enumerate(choices_list)
        )
        blocks.append(
            f'<article class="grammar-question" data-answer="{answer}"><p>{index}. {esc(prompt)}</p><div class="grammar-choices">{choice_html}</div></article>'
        )
    return "\n".join(blocks)


def summary_cards(unit: dict) -> str:
    labels = ["Words", "Reading", "Grammar", "Writing"]
    blocks = []
    for index, (label, statement) in enumerate(zip(labels, unit["can_do"])):
        pills = ""
        if index == 0:
            word_pills = "".join(
                f'<span class="summary-pill">{esc(word)}</span>'
                for word, _ in unit["words"][:4]
            )
            pills = f'<div class="summary-pills">{word_pills}</div>'
        blocks.append(
            f'<div class="summary-card"><div class="h">{label}</div><p>I can {esc(statement)}.</p>{pills}</div>'
        )
    return "\n".join(blocks)


def quiz(questions: list[tuple[str, list[str], int]]) -> str:
    blocks = []
    for index, (prompt, choices_list, answer) in enumerate(questions):
        rotation = (sum(ord(character) for character in prompt) + index) % len(choices_list)
        displayed_choices = choices_list[rotation:] + choices_list[:rotation]
        displayed_answer = (answer - rotation) % len(choices_list)
        choice_html = "\n".join(
            f'<button class="choice" type="button" data-choice="{choice_index}" aria-pressed="false">{esc(choice)}</button>'
            for choice_index, choice in enumerate(displayed_choices)
        )
        blocks.append(
            f'<article class="question" data-answer="{displayed_answer}"><p>{index + 1}. {esc(prompt)}</p><div class="choices">{choice_html}</div></article>'
        )
    return "\n".join(blocks)


def render_page(unit: dict) -> str:
    number = unit["number"]
    frames = "\n".join(f'<div class="frame">{esc(frame)}</div>' for frame in unit["frames"])
    mind_map_figure = ""
    if unit.get("mind_map_alt"):
        mind_map_figure = (
            f'<figure class="vocab-figure mind-map-figure"><img src="assets/images/mind-map.webp" alt="{esc(unit["mind_map_alt"])}"><figcaption>{esc(unit["mind_map_caption"])}</figcaption></figure>'
        )
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>OD3 Unit {number} · {esc(unit["title"])}</title>
  <style>{CSS}</style>
</head>
<body>
  <main class="page" id="top">
    <nav class="topbar" aria-label="Course navigation"><a href="../../../levels/od-level-3.html">← OD Level 3</a><a href="../../../index.html">Home</a></nav>
    <header class="hero">
      <p class="eyebrow">OD Level 3 · Unit {number}</p>
      <h1>{esc(unit["title"])}</h1>
      <p class="unit-title">Think · Explain · Write</p>
      <p class="goal">Goal: {esc(unit["goal"])}</p>
    </header>
    <nav class="map" aria-label="Learning map"><a href="#vocabulary">Words</a><a href="#knowledge">Reading</a><a href="#grammar">Grammar</a><a href="#writing">Writing</a></nav>

    <section class="section" id="vocabulary">
      <h2>1 Key Vocabulary</h2>
      <p class="purpose">Goal: use the picture, then tap or drag each word into the correct group.</p>
      <figure class="vocab-figure"><img src="assets/images/vocabulary.webp" alt="Ten-picture vocabulary grid for {esc(unit['title'])}"><figcaption>Look from left to right, top row first, then bottom row.</figcaption></figure>
      <div class="card vocab-activity" data-activity="vocab-sort">
        <h3>Sort the Words</h3>
        <p class="sort-label">Move every word from the word bank to the best group.</p>
        <div class="bank drop-zone" id="vocab-bank" data-zone="bank" role="button" tabindex="0" aria-label="Vocabulary word bank">{vocabulary_chips(unit["words"])}</div>
        <div class="zones">{vocabulary_zones(unit["word_groups"])}</div>
        <div class="actions"><button class="action" id="check-vocabulary" type="button">Check Answers</button><button class="action secondary" id="reset-vocabulary" type="button">Start Over</button></div>
        <p class="report vocab-report" id="vocabulary-report" aria-live="polite">Words left: 10 (done 0 / 10)</p>
      </div>
      <div class="card"><h3>Useful phrases</h3><div class="phrase-row">{chips(unit["phrases"])}</div></div>
    </section>

    <section class="section" id="knowledge">
      <h2>2 Knowledge List Guide</h2>
      <p class="purpose">Goal: use the reading skill to organize key information.</p>
      <div class="card"><h3>{esc(unit["skill_title"])}</h3><p>{esc(unit["skill_text"])}</p><div class="skill-grid">{mini_cards(unit["skill_examples"])}</div></div>
      <div class="card"><h3>Reading anchors</h3><ul class="point-list">{reading_points(unit["reading_points"])}</ul></div>
    </section>

    <section class="section" id="mind-map">
      <h2>3 Mind Map Workshop</h2>
      <p class="purpose">Goal: organize the reading and retell it in order.</p>
      {mind_map_figure}
      <div class="retell-overview">
        <article class="retell-card"><strong>Words</strong><p>{esc(", ".join(unit["retell_words"]))}</p></article>
        <article class="retell-card"><strong>Story</strong><p>{esc(unit["retell_story"])}</p></article>
        <article class="retell-card"><strong>Big Question</strong><p>{esc(unit["retell_big_question"])}</p></article>
      </div>
      <div class="card model retell-model"><h3>Try this retell</h3><p>{esc(unit["retell_model"])}</p></div>
    </section>

    <section class="section" id="grammar">
      <h2>4 Grammar and Expression</h2>
      <p class="purpose">Goal: understand the pattern, study examples, and use the grammar in a clear sentence.</p>
      <div class="card"><h3>{esc(unit["grammar_title"])}</h3><div class="rule-grid">{grammar_rules(unit["grammar_rules"])}</div></div>
      <div class="card"><h3>Pattern Builder</h3><p>Read each pattern from left to right. Then say the example aloud.</p><div class="grammar-pattern-grid">{grammar_patterns(unit["grammar_patterns"])}</div></div>
      <div class="card"><h3>Examples in Context</h3><div class="grammar-example-list">{grammar_examples(unit["grammar_examples"])}</div></div>
      <div class="card watch-out"><h3>Watch Out!</h3><p>{esc(unit["grammar_watch_out"])}</p></div>
      <div class="card expression"><h3>Expression to remember</h3><p>{esc(unit["expression"])}</p></div>
      <div class="card" data-activity="grammar-practice">
        <h3>Grammar Practice</h3>
        <p>Choose one answer for each sentence. Then check your work.</p>
        <div class="grammar-quiz">{grammar_practice(unit["grammar_practice"])}</div>
        <div class="actions"><button class="action" id="check-grammar" type="button">Check Answers</button><button class="action secondary" id="reset-grammar" type="button">Start Over</button></div>
        <p class="report" id="grammar-report" aria-live="polite">Choose one answer for each question.</p>
      </div>
    </section>

    <section class="section" id="challenge">
      <h2>5 Challenge Practice</h2>
      <p class="purpose">Goal: combine reading clues, vocabulary, and grammar to solve each problem.</p>
      <div class="quiz">{quiz(unit["questions"])}</div>
      <div class="actions"><button class="action" id="check-challenge" type="button">Check Answers</button><button class="action secondary" id="reset-challenge" type="button">Start Over</button></div>
      <p class="report" id="challenge-report" aria-live="polite">Choose one answer for each question.</p>
    </section>

    <section class="section" id="writing">
      <h2>6 Writing Task</h2>
      <p class="purpose">Goal: plan a paragraph and write it on paper.</p>
      <div class="card"><h3>{esc(unit["writing_title"])}</h3><p>{esc(unit["writing_tip"])}</p></div>
      <div class="card model"><h3>Model paragraph</h3><figure class="writing-figure"><img src="assets/images/writing-model.webp" alt="Picture support for the model paragraph: {esc(unit['writing_title'].rstrip('.'))}" loading="lazy"><figcaption>Look at the picture, then read the model paragraph.</figcaption></figure><p>{esc(unit["model"])}</p></div>
      <div class="card"><h3>Sentence frames</h3><div class="frames">{frames}</div></div>
      <div class="card paper-note"><h3>Paper task</h3><p>Write your complete paragraph neatly on paper. Check capitals, punctuation, and the unit grammar. Then give it to your teacher.</p></div>
    </section>

    <section class="section summary" id="wrap-up">
      <h2>7 Wrap-Up</h2>
      <p class="summary-lead">Great work! Check what you can do now.</p>
      <div class="summary-check">Goal: review the unit words, reading skill, grammar, and paper writing.</div>
      <div class="summary-grid">{summary_cards(unit)}</div>
    </section>

    <nav class="footer-nav" aria-label="Page shortcuts"><a href="#top">Back to Top</a><a href="#vocabulary">Words</a><a href="#challenge">Practice</a><a href="#writing">Paper Draft</a></nav>
    <footer class="course-footer">OD3 Unit {number} · {esc(unit["title"])}</footer>
  </main>
  <script>{JS}</script>
</body>
</html>
'''


def main() -> None:
    for unit in UNITS:
        number = unit["number"]
        page_dir = ROOT / "public" / "units" / "od3" / f"unit-{number:02d}"
        (page_dir / "assets" / "images").mkdir(parents=True, exist_ok=True)
        page_path = page_dir / "index.html"
        page_path.write_text(render_page(unit), encoding="utf-8")
        print(f"Wrote {page_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
