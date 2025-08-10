# importing imageio for making gifs and shorting its name to iio for easy use
import imageio.v3 as iio

# creating list of the images that I want to convert to gif as well as creating a blank image list for capturing the images and turning them to a gif
filenames = ['cat1.png', 'cat2.png', 'cat3.png']
images = [ ]

# for loop to go throughthe files and add the images to image list - imread function in imageio helps in doing this.
for filename in filenames:
  images.append(iio.imread(filename))

# using imwrite function to convert images to gif - '' is the file name, images is the list name, duration is duration of each image in gif in milliseconds, loop = 0 means that it should loop infinitely
iio.imwrite('cat_result.gif', images, duration = 500, loop = 0)
