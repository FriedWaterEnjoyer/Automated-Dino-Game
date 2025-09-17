#//// Imports ////#


import pyautogui # For automating tasks. (Takes control over keyboard and mouse in the process)
from selenium import webdriver
import time
import math


#//// Constants ////#


DA_URL = "https://elgoog.im/dinosaur-game/"


#//// Selenium Webdriver Setup ////#


da_options = webdriver.ChromeOptions()

da_options.add_experimental_option("detach", True)

da_webdriver = webdriver.Chrome(options=da_options)


#//// Website Shenanigans ////#


da_webdriver.get(DA_URL)

da_webdriver.maximize_window() # Speaks for itself.


#---- Short explanation ----#

# Take a screenshot of the game (preferably in black & white due to Machine Learning stuff),

# Draw rectangles for the birds and cacti, so that the pyautogui knows what to avoid. (And when).

#---- Playing The Game ----#


#---- Declaring Search Parameters ----#

y1, y2, x_s, x_e = 720, 640, 455, 568 # Cactus search params. (I can't believe I actually typed this...)

# x_e - the initial width of the search (will be adjusted over time).

y_bird = 785 # Bird search params.

#---- Declaring Time Parameters ----#

jump_time, last_jump, current_jump, last_int = 0, 0, 0, 0 # They will determine the longevity of the jump.

# (+ How long the jump should be).


def pixel_get(img, x, y): # A function that retrieves the color of any given position.

    da_px = img.load()

    return da_px[x, y]



if __name__ == "__main__":

    time.sleep(3) # Leisure time for the browser to load.

    pyautogui.press("up") # Turning the game on.

    i = 0

    while True:

        da_img = pyautogui.screenshot(region=(0, 102, 1920, 872)) # Specifying the coordinates of the screenshot.

        da_img.save("gameplay_screen.jpg") # Saving the screenshot.

        da_bg_color = pixel_get(da_img, 100, 100) # Getting default bg color. (In order to detect a change in the bg itself).

        # This will be the main indicator, that either a cactus or a bird is ahead of the dinosaur.


        #---- Checking For Obstacles ----#

        for i in reversed(range(x_s, x_e)):

            if pixel_get(da_img, i, y1) != da_bg_color or pixel_get(da_img, i, y2) != da_bg_color: # Responsible for cactus detection.

                pyautogui.press("up")

                jump_time = time.time() # Keeping track of the jump.

                current_jump = jump_time # Storing it into a current_jump variable.

                break

            if pixel_get(da_img, i, y_bird) != da_bg_color: # Responsible for the bird detection.

                pyautogui.keyDown("down")

                time.sleep(0.4)

                pyautogui.keyUp("down")

                # The code above holds the "down" key for 0.4 before releasing it with .keyUp() function.

                break


        #---- Adjusting For the Speed ----#

        int_time = current_jump - last_jump # Comparing the speeds of the current and last jumps.


        if last_int != 0 and math.floor(int_time) != math.floor(last_int): # If these speeds don't match - do the actions below.

            x_e += 5 # Increase the width of the search

            if x_e >= 1920: # I.e., if the width search has acceded the width of the screen - roll it back to 1920.

                x_e = 1920

        #---- Updating The Times ----#


        last_jump = jump_time

        last_int = int_time


# YUIPEEE :3

# My man did amazing. Around 3385 points. I'm proud of him :3
