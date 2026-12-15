import bpy, sys, os, glob
src, dst = sys.argv[sys.argv.index('--')+1:][:2]
sc = bpy.context.scene; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 82
for p in glob.glob(os.path.join(src, '*.png')):
    im = bpy.data.images.load(p); out = os.path.join(dst, os.path.basename(p)[:-4] + '.jpg')
    im.save_render(out, scene=sc); bpy.data.images.remove(im)
