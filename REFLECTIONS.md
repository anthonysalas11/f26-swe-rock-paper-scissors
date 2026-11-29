# Reflections

1. Share one aspect of building this project you found challenging and how you
   overcame it.

[While building this project, I struggled with understanding how the different functions worked together. At first, it was confusing to understand how one function could return information that another function needed. I overcame this by working on each function separately and testing it to see what it did. For example, `determine_winner()` returns the result of each round, and `update_stats()` uses that result to update the score. This helped me understand how functions communicate with each other and made my code easier to organize.]

2. Share one technical concept that you gained a deeper understanding of
   through building this project. Explain that concept in simple terms and
   explain how it is used in your project.

[One concept I gained a much better understanding of was using dictionaries in Python. A dictionary stores information using keys and values. In my project, I used a dictionary called `game_stats` to help keep track of wins, losses, and ties. Each time a round finishes, the `update_stats()` function checks the result and increases the correct value by one. This allows my game to keep track of the player's score throughout multiple rounds. I also learned how to use `sum(game_stats.values())` to calculate the total number of games without adding each category manually ]
