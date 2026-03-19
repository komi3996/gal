# 游戏的脚本可置于此文件中。
init -2:
    # ======================
    # 彻底修复：对话框 + 角色对话强制显示
    # ======================
    style say_window is default:
        background Frame("images/ok1.png", 15, 15)
        xfill True
        ysize 240
        xalign 0.5
        yalign 1.0
        left_padding 30
        right_padding 30
        top_padding 20
        bottom_padding 20

    style say_label is default:
        color "#f496c8"
        size 24
        bold False
        outlines [ (1, "#fff", 0, 0) ]
        yoffset 5

    style say_dialogue is default:
        color "#ffffff"
        size 32
        bold False
        outlines [ (1, "#333", 0, 0) ]
        yoffset 10

init python:
    style.say_dialogue.bold = False
    style.say_label.bold = False

# ========== 全局初始化 ==========
init python:
    # 标记是否从结局返回（避免触发开场动画）
    if not hasattr(persistent, "from_end") or persistent.from_end is None:
        persistent.from_end = False
    # 确保persistent.cg_unlocked是字典（若不存在则初始化）
    if not hasattr(persistent, "cg_unlocked") or persistent.cg_unlocked is None:
        persistent.cg_unlocked = {"end_kind": False, "end_protect": False}
    # 确保persistent.story_unlocked是字典
    if not hasattr(persistent, "story_unlocked") or persistent.story_unlocked is None:
        persistent.story_unlocked = {"end_kind": False, "end_protect": False}
    gallery_tab = "cg"
    # 注册音乐频道
    renpy.music.register_channel("menu", "music", True)
    renpy.music.register_channel("scene", "music", True)
    # 角色文字格式补充
    style.say_window.xfill = True
    style.say_window.yfill = False  # 固定高度，确保底部充满
    style.say_window.left_padding = 20
    style.say_window.right_padding = 20
    style.say_window.top_padding = 15
    style.say_window.bottom_padding = 15

    

    # 玩家选择的城市
    player_city = "未选择"

# ========== 续作专属音乐 ==========
define audio.chengdu_bgm = "audio/chengdu_bgm.mp3"
define audio.sweet_date = "audio/sweet_date.mp3"
define audio.train_sound = "audio/train_sound.mp3"

# ========== 精致粉色文字开场（取消粗体） ==========
# 白色背景屏幕（去掉纹理依赖）
screen intro_white_bg():
    add Solid("#ffffff")  # 使用Solid确保纯白色

# 逐字显示的文本样式（去掉字体依赖+取消粗体）
style intro_pink_text:
    color "#ff69b4"  # 亮粉色
    outlines [ (2, "#ffffff", 0, 0) ]  # 白色描边，让文字更清晰
    size 40
    bold False  # 取消粗体
    text_align 0.5  # 居中对齐
    xalign 0.5
    yalign 0.5
    slow_cps 20  # 控制逐字显示速度

style intro_small_text:
    color "#ff69b4"  # 亮粉色
    outlines [ (1, "#ffffff", 0, 0) ]
    size 28
    bold False  # 保持非粗体
    text_align 0.5
    xalign 0.5
    yalign 0.5
    slow_cps 25

style intro_author_text:
    color "#ff69b4"  # 亮粉色
    outlines [ (1, "#ffffff", 0, 0) ]
    size 32
    bold False  # 取消粗体
    italic True
    text_align 0.5
    xalign 0.5
    yalign 0.5
    slow_cps 20

# ========== 开场逻辑（简化版） ==========
label before_main_menu:
    # 如果从结局返回，直接播放主菜单音乐
    if persistent.from_end:
        $ persistent.from_end = False
        play music "menu_ukulele.mp3" fadein 3.0 volume 0.7
        return
    
    # 显示纯白色背景
    show screen intro_white_bg
    pause 0.5
    
    # 第一段：标题
    "{cps=20}{color=#ff69b4}【创作初衷】{/color}{/cps}"
    pause 1.0
    
    # 第二段：计算机专业背景
    "{cps=25}{color=#ff69b4}大家好，我是这个自制gal的作者。{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}今年刚上大一，想找点事情就试试看做个小的个人项目。{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}可以积累一点项目经验，{/color}{/cps}"
    "{cps=25}{color=#ff69b4}更重要的是——做自己喜欢的事情，真的很开心。{/color}{/cps}"
    pause 1.0
    
    # 第三段：灵感来源
    "{cps=25}{color=#ff69b4}这个想法的种子，其实源于《沙湖神》。（没错，就是那个B站up主的作品）{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}看到那种充满真诚的个人创作，虽然有点难看哈哈哈{/color}{/cps}"
    "{cps=25}{color=#ff69b4}我突然想到：{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}「为什么我不能也做一个属于自己的温柔故事呢？」{/color}{/cps}"
    pause 1.0

    "{cps=25}{color=#ff69b4}于是，借着计算机专业的「技能加成」（笑），{/color}{/cps}"
    pause 1.0

    "{cps=25}{color=#ff69b4}我开始学习Ren'Py引擎，研究剧情设计，绘制简单的素材...{/color}{/cps}"
    pause 1.0
    
    # 第四段：创作理念
    "{cps=25}{color=#ff69b4}于是，李思琪的故事诞生了。{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}她不是什么惊天动地的女主角，{/color}{/cps}"
    "{cps=25}{color=#ff69b4}没有超能力，也不是转校生。{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}她只是一个会在傍晚的海河边散步，{/color}{/cps}"
    "{cps=25}{color=#ff69b4}会和你分享城市故事，{/color}{/cps}"
    "{cps=25}{color=#ff69b4}会在小吃店里开心地吃着面的普通女孩。{/color}{/cps}"
    pause 1.0
    
    # 第五段：核心思想
    "{cps=25}{color=#ff69b4}这个游戏没有复杂的系统，没有宏大的世界观。{/color}{/cps}"
    "{cps=25}{color=#ff69b4}它只是一个小小的、温柔的故事。{/color}{/cps}"
    pause 0.8
    
    "{cps=25}{color=#ff69b4}是我用代码、文字和心意编织的一个小世界。{/color}{/cps}"
    pause 1.0
    
    # 第六段：感谢和寄语
    "{cps=25}{color=#ff69b4}特别感谢《沙湖神》给我的启发，{/color}{/cps}"
    "{cps=25}{color=#ff69b4}也感谢每一个愿意花时间体验这个故事的你们。{/color}{/cps}"
    pause 1.0

    "{cps=25}{color=#ff69b4}希望能在这个快节奏的世界里，给你带来一点点温暖和慰藉。{/color}{/cps}"
    pause 1.0
    
    # 第八段：最终寄语
    "{cps=25}{color=#ff69b4}愿你在李思琪的故事里，找到属于自己的温柔时光。{/color}{/cps}"
    "{cps=25}{color=#ff69b4}致每一个相信美好的人{/color}{/cps}"
    pause 1.0
    
    # ------------- 你要加的版权说明 -------------
    "{cps=25}{color=#ff69b4}游戏内的场景照片，大部分由我亲自拍摄。{/color}{/cps}"
    "{cps=25}{color=#ff69b4}少数来自网络的图片，均已获得原拍摄者授权使用。{/color}{/cps}"
    "{cps=25}{color=#ff69b4}感谢每一位愿意分享美好瞬间的创作者。{/color}{/cps}"
    pause 1.0

    # 作者署名
    "{cps=20}{color=#ff69b4}——一个想做点有趣事情的小古{/color}{/cps}"
    pause 2.0
    
    # 隐藏背景屏幕
    hide screen intro_white_bg
    
    # 淡入主菜单
    scene black with dissolve
    pause 1.0
    play music "menu_ukulele.mp3" fadein 3.0 volume 0.7
    return

# ========== 【必加！所有图片全局定义，确保Ren'Py能识别】 ==========
image gouzi = "images/gouzi.png"
image gouzi2 = "images/gouzi2.png"
image beijing = "images/beijing.png"
image shitang = "images/shitang.png"
image shitangyejing = "images/shitangyejing.png"
image end_kind_cg = "images/end_kind_cg.png"
image end_protect_cg = "images/end_protect_cg.png"
image bg_jianxiang = "images/bg_jianxiang.png"
image zhucaidanbeijing = "images/zhucaidanbeijing.png"
image lock = "images/lock.png"

# 场景图片定义
image skyline = "images/skyline.png"
image chengdu_kuanzhai = "images/chengdu_kuanzhai.png"
image chengdu_panda = "images/chengdu_panda.png"
image chengdu_teahouse = "images/chengdu_teahouse.png"
image chuancai = "images/chuancai.png"
image jinli = "images/jinli.png"
image chengdu_night = "images/chengdu_night.png"
image message_bg = "images/message_bg.png"
image train_scene = "images/train_scene.png"
image station_scene = "images/station_scene.png"
image map = "images/map.png"
# 续作新增图片
image chengdu_craft_workshop = "images/chengdu_craft_workshop.png"
image chengdu_park = "images/chengdu_park.png"
image room = "images/room.png"
image chengdu_keychain = "images/chengdu_keychain.png"
image chengdu_memory_cg = "images/chengdu_memory_cg.png"
image lsc_bubble = "images/lsc_bubble.png"  # 李思琪白色气泡
image my_bubble = "images/my_bubble.png"    # 我的绿色气泡
image chengdu_station_background = "images/chengdu_station_background.png"
image heartbeat = "images/heartbeat.png"
# 补充缺失的图片定义（避免报错）
image chengdu_station = "images/chengdu_station.png"
image knight = "images/knight.png"  # 复用宽窄巷子图
image changyi = "images/changyi.png"            # 复用gouzi2图
image player_room = "images/room.png"          # 复用room图

# ========== 定义：主菜单图片 铺满全屏且完整显示（无修改） ==========
transform bg_fullscreen:
    xalign 0.5 yalign 0.5
    fit "cover"
    zoom 1.05

# ========== 结局CG专用显示效果 - 居中全屏+温柔淡入（修复全屏） ==========
transform cg_end_style:
    xalign 0.5 yalign 0.5
    fit "cover"  # 新增：让图片自适应屏幕并铺满，无黑边
    alpha 0.0
    linear 1.5 alpha 1.0
    zoom 1.1  # 微调缩放，确保完全覆盖屏幕（可根据图片比例调整）

# ========== 熊猫钥匙扣专用：高度填满屏幕，宽度保持原图 ==========
transform keychain_full_height:
    ysize config.screen_height  # 高度强制等于屏幕高度
    xsize None                  # 宽度保持原图比例，不拉伸
    xalign 0.8                  # 水平位置靠右（可调整：0=最左，0.5=居中，1=最右）
    yalign 0.0                  # 垂直顶部对齐，高度从顶到底填满
    fit "height"                # 优先适配高度，避免图片变形

# ========== ✅【重点修正：全部锁死统一尺寸+位置】3张照片显示大小/位置 完全一模一样 无差别 ✅ ==========
# 1. 原版照片 gouzi.png - 固定尺寸+淡入
transform gouzi_style:
    left
    xoffset 90
    yoffset -10
    size (300, 500)  # 强制固定显示尺寸
    alpha 0.0
    linear 1.0 alpha 0.99

# 2. 隐藏样式 - 统一缩小淡出
transform gouzi_hide:
    left
    xoffset 90
    yoffset -10
    size (300, 500)
    alpha 0.99
    linear 0.8 alpha 0.0 zoom 0.58

# 3. 开心版 gouzi2.png - 固定尺寸+滑入
transform gouzi2_style:
    left
    xoffset 180
    yoffset -10
    size (300, 500)
    alpha 0.0
    linear 0.9 alpha 0.99 xoffset 90

# ========== 心跳动画 ==========
transform heartbeat_anim:
    alpha 0.0
    zoom 0.5
    parallel:
        linear 0.5 alpha 1.0
        pause 0.2
        linear 0.5 alpha 0.0
    parallel:
        linear 1.2 zoom 1.0
    repeat 3

# ========== 自定义主菜单：图片铺满全屏且完整显示【补全images路径】 ==========
screen main_menu():
    add "images/zhucaidanbeijing.png" at bg_fullscreen
    use navigation

# ========== ✅ 核心修改：角色文字格式 【李思琪】+「台词」 颜色不变 完美匹配 ✅ ==========
define lsc = Character("李思琪", color="#febedf", what_prefix="「", what_suffix="」")
define me = Character("我", color="#ffffff", what_prefix="「", what_suffix="」")
define n = Character(None, what_color="#000000", what_prefix="「", what_suffix="」")

# ========== 场景一：海河夜景 (开局显示照片，完美时机！全程展示，氛围感拉满)【补全images路径】 ==========
label start:
    scene black
    show beijing at bg_fullscreen  # 背景铺满全屏
    show gouzi at gouzi_style  # 用定义好的image名
    play scene "beijing.mp3" fadein 2.0
    n "夜色深沉，天津的海河在月光下漾着细碎的银光，五大道的洋楼静立在晚风里，温柔又绵长。"
    n "李思琪站在身侧，眉眼温柔，轻声对你开口，晚风里都是温柔的气息。"

    lsc "天津的夜晚总是这样，慢下来的时候，连风都是温柔的。"
    lsc "你愿意陪我走走吗？想和你说说这座城市的故事。"

    me "当然愿意，能和你一起走走，听听天津的故事，再好不过了。"
    me "我一直觉得五大道的洋楼，都藏着说不尽的温柔往事。"

    menu:
        "想听你讲讲五大道洋楼的故事":
            me "我想听你讲讲这里的洋楼故事，慢慢说就好。"
            lsc "太好了，那我就讲给你听，这个故事就发生在大理道的百年洋楼里。"
            jump story_a

        "先和你走走海河，下次再听故事":
            me "不如我们先沿着海河走走吧，晚风这么舒服，故事可以慢慢听。"
            lsc "好呀，都听你的，我们就这样慢慢走，就很好。"
            jump scene_canteen

# ========== 李思琪讲洋楼故事 (照片一直显示，适配海河夜景氛围) ==========
label story_a:
    lsc "民国年间，这五大道住过许多留洋归来的人，大理道的那栋洋楼里，曾住着一位温柔的女先生。"
    lsc "她总爱在午后坐在窗边，看着海河的落日画画，一画就是一下午，她说天津的落日，是暖到心底的温柔。"
    lsc "后来岁月流转，洋楼换了一代又一代的主人，可那扇看落日的窗，却从来没有变过样子。"
    lsc "我每次路过那里，都觉得好像还能看见她执笔的模样，安安静静的，美好又温柔。"

    me "这个故事真的好美，原来这些洋楼里，藏着这么温柔的过往。"
    me "被你这么一说，我好像也能感受到那份安静的美好，和这座城市的温柔。"

    lsc "天津的美好，从来都不是轰轰烈烈的，是融进烟火气里的温柔，就像此刻身边有你的感觉。"
    lsc "能和你分享这些故事，对我来说，就是最幸福的事。"

    me "能听你讲这些，我也觉得特别开心，谢谢你。"
    jump scene_canteen

# ========== 场景二：食堂吃饭 (✅ 隐藏照片！食堂暖光近景，专注剧情氛围，不遮挡画面)【补全images路径】 ==========
label scene_canteen:
    scene black
    show shitang at bg_fullscreen  # 背景铺满全屏
    hide gouzi at gouzi_hide  # 用定义好的image名
    play scene "beijing.mp3" fadein 2.0
    n "夜色渐深，晚风带着凉意，你和李思琪并肩走进了街边的小食堂。"
    n "暖黄的灯光漫过木质的桌椅，空气中飘着饭菜的香气，让人一下子就放松下来。"

    lsc "这家食堂我常来，他们家的番茄牛腩面超好吃，汤底都是每天现熬的。"
    lsc "老板人也很好，每次都会给我多加一勺牛肉呢。"
    me "那我就点和你一样的吧，能被你推荐的，肯定不会错。"

    lsc "好呀！等面的时候，我再给你讲讲这家食堂的小故事吧。"
    me "洗耳恭听~"

    lsc "这家店开了快十年了，老板和老板娘是一对夫妻，以前是在路边摆摊的。"
    lsc "后来攒了钱开了这家小店，好多学生和上班族都爱来，大家都说，这里的面有「家的味道」。"
    me "听起来就很温暖，难怪你总来这里。"

    n "老板端着两碗热气腾腾的面走了过来，浓郁的番茄香扑面而来，牛腩炖得软烂，衬得暖黄的灯光都更温柔了。"
    lsc "快尝尝！小心烫哦。"
    me "（吹了吹面条，送入口中）哇，真的好好吃！汤底酸甜浓郁，牛腩也太入味了吧！"

    lsc "我就说嘛！每次我吃到撑，都舍不得放下筷子。"
    lsc "（托着下巴看着你笑）看你吃得这么香，我都觉得更有食欲了。"
    me "那以后我们可以常来呀，我请你吃牛腩面。"
    lsc "好呀好呀！下次我还要带你尝尝他们家的糖醋里脊，也是招牌呢！"

    n "暖光映着两个人的笑脸，碗筷碰撞的声音清脆悦耳，窗外的夜色好像也变得更温柔了。"
    jump back_home

# ========== 新增剧情1：夜色温柔，各自回家 (全程隐藏照片，专注道别暖心剧情)【补全images路径】 ==========
label back_home:
    scene black
    show shitangyejing at bg_fullscreen  # 背景铺满全屏
    n "夜色越来越浓，食堂的灯光在夜色里晕开一圈暖黄的光，我们吃完面，并肩走出了小店。"
    n "晚风带着微凉的温度，吹起路边的落叶，街道上的行人渐渐变少，只剩下路灯拉长的身影。"
    
    lsc "今天真的很开心，谢谢你陪我吃饭，还听我讲那些无聊的故事。"
    lsc "时间不早啦，我家就在前面那个路口，你也早点回家吧，路上小心。"
    
    me "我才要谢谢你，今天的时光特别美好，我送你到路口吧。"
    
    lsc "不用不用，很近的，你快回去吧～明天我再找你好不好？"
    me "好，那你到家记得告诉我，晚安。"
    lsc "嗯！晚安～"
    
    n "李思琪笑着朝我挥挥手，转身走进了路口的巷子里，身影慢慢融进温柔的夜色里。"
    n "我站在原地看了一会儿，也转身走向了回家的方向，心里满是甜甜的暖意。"
    n "一夜安稳，晨光熹微。第二天一早，手机就传来了思琪的消息。"
    
    lsc "(发来消息) 醒啦吗？今天天气超好，要不要一起出来逛逛呀？"
    me "当然醒啦，随时都可以，你想去哪里？"
    lsc "(发来消息) 我们去市中心的商业街吧，有新开的甜品店，还能逛逛小店～"
    me "好，我马上出发，我们在商业街门口见！"
    
    jump dating

# ========== 新增剧情2：阳光正好，甜蜜约会 (✅ 切换开心版照片，大小和原版完全一致)【补全images路径】 ==========
label dating:
    scene black
    show beijing at bg_fullscreen  # 背景铺满全屏
    show gouzi2 at gouzi2_style  # 用定义好的image名
    play scene "menu_ukulele.mp3" fadein 2.0
    n "午后的阳光温柔地洒下来，商业街里人来人往，热闹却不喧嚣。"
    n "我和李思琪并肩走在街道上，逛着琳琅满目的小店，聊着轻松的话题，偶尔停下脚步看看橱窗里的小玩意。"
    
    lsc "你看这家甜品店的橱窗，好多好看的蛋糕和冰淇淋，我们进去尝尝吧！"
    me "好啊，你想吃什么，我请你。"
    
    lsc "哇，太好了！我要一个草莓大福，再要一杯蜜桃乌龙，你呢？"
    me "我和你一样就好。"
    
    n "我们坐在甜品店靠窗的位置，阳光透过玻璃窗洒进来，草莓大福软糯香甜，蜜桃乌龙清甜回甘。"
    n "我们聊着天，笑着闹着，时光在甜蜜的氛围里慢慢流淌，连风都变得温柔起来。"
    
    lsc "吃饱喝足啦，我们再去前面的文创店逛逛吧，听说里面有好多可爱的小摆件。"
    me "好，都听你的。"
    
    n "我们走出甜品店，刚拐过街角，准备往文创店走的时候，前方突然传来一阵嘈杂的争执声——"
    jump accident

# ========== 新增核心剧情：突发事件 + 关键双选择 ==========
label accident:
    n "前方不远处，两个路人因为碰撞发生了争执，声音越来越大，情绪也越来越激动。"
    n "其中一人情绪失控，抬手推了对方一把，对方没站稳，直接摔倒在地，膝盖磕在了台阶上，瞬间红了一片。"
    n "推人的路人见状，不仅没有道歉，反而还想上前理论，周围的人都纷纷避让，没人敢上前帮忙。"
    n "摔倒的路人捂着膝盖，疼得站不起来，场面一下子变得混乱起来。李思琪下意识地拉住了我的衣角，眼神里带着一丝慌乱。"
    
    lsc "怎、怎么办啊？那个人摔倒了，好像摔得不轻..."
    
    menu:
        "优先上前帮忙，看看摔倒的人有没有事【善良正义支线】":
            jump choice_kind
        "先护着思琪离开这里，避免卷入混乱【温柔护花支线】":
            jump choice_protect

# ========== 支线1：选择【优先上前帮忙】→ 切换温柔版照片，大小统一无偏差 ✅ ==========
label choice_kind:
    show gouzi2 at gouzi2_style
    me "别慌，我先过去看看情况，那个人摔得不轻，不能不管。"
    lsc "可是...会不会有危险啊？"
    me "放心吧，只是帮忙看看，不会有事的，你站在这里等我就好。"
    
    n "我快步走到摔倒的路人身边，蹲下身查看情况，对方的膝盖磕破了皮，渗出血迹，疼得眉头紧皱。"
    me "你还好吗？膝盖磕破了，我这里有创可贴，先贴上吧。要不要我帮你叫救护车？"
    
    n "摔倒的路人抬头看了看我，眼里满是感激，摇了摇头说只是皮外伤，不用麻烦。"
    n "推人的路人看到有人上前帮忙，也冷静了下来，意识到自己的错误，主动道歉并扶起了对方。"
    n "一场冲突就这样被化解，周围的人也纷纷投来赞许的目光。"
    
    n "我回到思琪身边，她看着我的眼神里带着一丝崇拜和温柔。"
    lsc "你真的太好了，愿意主动帮忙，我刚才都有点吓到了。"
    lsc "和你在一起，我觉得特别安心，你不仅温柔，还特别有担当。"
    
    me "只是做了该做的事而已，没事就好。"
    lsc "嗯！那我们不逛啦，我请你喝奶茶吧，谢谢你刚才的勇敢～"
    
    n "我们找了一家安静的奶茶店，坐在窗边喝着奶茶，聊着天，阳光洒在身上，温暖又舒服。"
    n "经过这件事，我们之间的距离好像又拉近了一步，彼此的心意也更加清晰。"
    
    jump end_kind

# ========== 支线2：选择【先护着思琪离开】→ 切换温柔版照片，大小统一无偏差 ✅ ==========
label choice_protect:
    show gouzi2 at gouzi2_style
    me "这里太乱了，我们先离开吧，别被卷入麻烦里，你的安全最重要。"
    me "我牵着思琪的手，转身快步走到了旁边的小巷子里，远离了混乱的现场。"
    
    lsc "谢谢你...刚才我真的有点害怕，还好有你在。"
    lsc "你总是把我放在第一位，不管什么时候，都先想着保护我。"
    
    me "保护你是应该的，我不想让你受到任何一点惊吓，安稳最重要。"
    
    n "思琪的脸颊微微泛红，低着头，手指轻轻勾着我的衣角，眼神里满是依赖和欢喜。"
    n "我们在安静的巷子里慢慢走着，巷子里种着满楼的蔷薇花，风吹过，花香四溢。"
    
    lsc "其实我知道你是个很善良的人，只是你更在意我的感受，对不对？"
    me "嗯，你的开心和安稳，比什么都重要。"
    
    lsc "我真的好喜欢你这样的温柔，和你在一起，我觉得特别幸福。"
    
    n "阳光透过蔷薇花的缝隙洒下来，落在我们身上，形成斑驳的光影，空气里都是甜甜的花香和心动的味道。"
    
    jump end_protect

# ========== ✅结局1：善良正义支线 → 解锁CG+显示你的【end_kind_cg.png】结局图 ✅【补全images路径】 ==========
label end_kind:
    hide gouzi2 at gouzi_hide
    $ persistent.cg_unlocked["end_kind"] = True
    $ persistent.story_unlocked["end_kind"] = True
    scene black
    show end_kind_cg at cg_end_style
    play scene "menu_ukulele.mp3" fadein 2.0 volume 0.6
    n "夕阳西下，晚霞把天空染成了温柔的橘粉色，我们并肩走在回家的路上。"
    lsc "今天真的太难忘了，不仅和你一起吃了甜品，还看到了你最温柔也最勇敢的一面。"
    lsc "我发现，和你在一起的每一天，都充满了惊喜和温暖。以后的日子，我们还要一起去更多的地方，好不好？"
    me "当然好，我想和你一起看遍世间风景，一起经历所有的美好。"
    lsc "那我们下次一起去海边吧，看看日出，吹吹海风～"
    me "一言为定！"
    
    n "李思琪笑得眉眼弯弯，眼里的星光比晚霞还要耀眼。"
    n "夜色温柔，晚风轻扬，两颗心紧紧相依，未来的美好，正在慢慢展开。"
    n "—— 温柔相遇，温暖相伴，故事未完待续 ❤️ ——"
    pause 5.0
    # 新增：标记从结局返回，然后return
    $ persistent.from_end = True
    return

# ========== ✅结局2：温柔护花支线 → 解锁CG+显示你的【end_protect_cg.png】结局图 ✅【补全images路径】 ==========
label end_protect:
    hide gouzi2 at gouzi_hide
    $ persistent.cg_unlocked["end_protect"] = True
    $ persistent.story_unlocked["end_protect"] = True
    scene black
    show end_protect_cg at cg_end_style
    play scene "menu_ukulele.mp3" fadein 2.0 volume 0.6
    n "黄昏的暮色温柔地笼罩着街道，路灯渐渐亮起，暖黄的光温柔又治愈。"
    lsc "今天的一切都刚刚好，有阳光，有花香，还有你陪在我身边。"
    lsc "我喜欢和你在一起的感觉，安稳又安心，不用害怕任何事，因为我知道你会一直护着我。"
    lsc "以后的每一天，我都想和你这样，慢慢走，慢慢聊，慢慢相爱。"
    me "我也是，能遇见你，是我这辈子最幸运的事，我会一直陪着你，护着你。"
    
    n "李思琪轻轻靠在我的肩头，晚风拂过，吹动她的发丝，温柔又美好。"
    n "世间最幸福的事，莫过于有人陪你看遍人间烟火，有人护你岁岁年年安稳无忧。"
    n "—— 心意如初，岁岁相伴，故事未完待续 ❤️ ——"
    pause 5.0
    # 新增：标记从结局返回，然后return
    $ persistent.from_end = True
    return

# ========== 先定义样式（放在init python外，全局作用域） ==========
style jianxiang_text:
    size 22
    color "#ffffff"

style jianxiang_title:
    size 32
    color "#f496c8"
    bold False  # 取消粗体

style jianxiang_button:
    size 24
    color "#ffffff"
    hover_color "#f496c8"

style jianxiang_button_small:
    size 22
    color "#f496c8"
    hover_color "#ffffff"

style jianxiang_button_close:
    size 26
    color "#f496c8"
    hover_color "#ffffff"

# ========== ✅鉴赏室界面（修复：字体颜色和布局） ==========
screen cg_gallery():
    tag menu
    add "images/bg_jianxiang.png" xalign 0.5 yalign 0.5 fit "cover" zoom 1.05
    
    # 左侧选项栏
    frame xpos 0.05 ypos 0.1 xsize 0.22 ysize 0.8 background "#00000066":
        vbox spacing 30 xalign 0.5 yalign 0.5:
            text " 鉴赏室 " style "jianxiang_title" xalign 0.5
            textbutton "CG图鉴" style "jianxiang_button" xalign 0.5 action SetVariable("gallery_tab", "cg")
            textbutton "剧情回顾" style "jianxiang_button" xalign 0.5 action SetVariable("gallery_tab", "story")
            textbutton "返回主菜单" style "jianxiang_button_small" xalign 0.5 action MainMenu()
    
    # 右侧内容区
    frame xpos 0.3 ypos 0.1 xsize 0.65 ysize 0.8 background "#00000066":
        vbox spacing 25 xalign 0.5 yalign 0.5:
            if gallery_tab == "cg":
                $ cg_count = sum(1 for k in persistent.cg_unlocked if persistent.cg_unlocked[k])
                # 字体改为黑色
                text "已解锁结局CG：{} / 2".format(cg_count) style "jianxiang_text" xalign 0.5 color "#000000"
                
                hbox spacing 60 xalign 0.5:
                    # 第一个CG位置
                    vbox spacing 10 xalign 0.5:
                        if persistent.cg_unlocked.get("end_kind", False):
                            button action Show("big_cg", cg_id="end_kind"):
                                add "images/end_kind_cg.png" xsize 350 ysize 250
                            text "温暖相伴结局" style "jianxiang_text" color "#f496c8" xalign 0.5
                        else:
                            # 添加锁定图标
                            add "images/lock.png" xsize 350 ysize 250 
                            # "未解锁"文字放在图片下方，居中显示
                            text "未解锁" style "jianxiang_text" color "#000000" xalign 0.5
                    
                    # 第二个CG位置
                    vbox spacing 10 xalign 0.5:
                        if persistent.cg_unlocked.get("end_protect", False):
                            button action Show("big_cg", cg_id="end_protect"):
                                add "images/end_protect_cg.png" xsize 350 ysize 250
                            text "岁岁相伴结局" style "jianxiang_text" color "#f496c8" xalign 0.5
                        else:
                            # 添加锁定图标
                            add "images/lock.png" xsize 350 ysize 250 xalign 0.5
                            # "未解锁"文字放在图片下方，居中显示
                            text "未解锁" style "jianxiang_text" color "#000000" xalign 0.5
            else:
                $ story_count = sum(1 for k in persistent.story_unlocked if persistent.story_unlocked[k])
                # 字体改为黑色
                text "已解锁结局剧情：{} / 2".format(story_count) style "jianxiang_text" xalign 0.5 color "#000000"
                vbox spacing 20 xalign 0.5:
                    if persistent.story_unlocked.get("end_kind", False):
                        textbutton "▶ 温暖相伴结局 · 完整剧情" style "jianxiang_button_small" xalign 0.5 action Show("story_view", story_id="end_kind")
                    else:
                        # 字体改为黑色
                        text "▶ 温暖相伴结局 · 完整剧情（通关解锁）" style "jianxiang_text" color "#000000" xalign 0.5
                    if persistent.story_unlocked.get("end_protect", False):
                        textbutton "▶ 岁岁相伴结局 · 完整剧情" style "jianxiang_button_small" xalign 0.5 action Show("story_view", story_id="end_protect")
                    else:
                        # 字体改为黑色
                        text "▶ 岁岁相伴结局 · 完整剧情（通关解锁）" style "jianxiang_text" color "#000000" xalign 0.5

# ========== ✅CG大图查看界面（修复重复定义问题） ==========
screen big_cg(cg_id="end_kind"):
    tag big_cg
    modal True
    add Solid("#000000aa")  # 半透明黑色背景
    
    if cg_id == "end_kind":
        add "images/end_kind_cg.png" xalign 0.5 yalign 0.5 zoom 1.2
    elif cg_id == "end_protect":
        add "images/end_protect_cg.png" xalign 0.5 yalign 0.5 zoom 1.2
    
    textbutton "✕ 关闭" style "jianxiang_button_close" xalign 0.5 ypos 0.95 action Hide("big_cg")
    # 点击空白处关闭
    button:
        xfill True yfill True
        background None
        action Hide("big_cg")
    key "hide_windows" action Hide("big_cg")

# ========== 剧情回顾弹窗 ==========
screen story_view(story_id="end_kind"):
    tag story_view
    modal True
    frame xpos 0.1 ypos 0.1 xsize 0.8 ysize 0.8 background "#00000090" padding (20,20):
        vbox spacing 15 xalign 0.5 yalign 0.5:
            if story_id == "end_kind":
                text "★ 温暖相伴结局 · 完整剧情 ★" style "jianxiang_title" xalign 0.5
                text "夕阳西下，晚霞把天空染成了温柔的橘粉色，我们并肩走在回家的路上。" style "jianxiang_text"
                text "李思琪：今天真的太难忘了，不仅和你一起吃了甜品，还看到了你最温柔也最勇敢的一面。" style "jianxiang_text"
                text "李思琪：我发现，和你在一起的每一天，都充满了惊喜和温暖。以后的日子，我们还要一起去更多的地方，好不好？" style "jianxiang_text"
                text "我：当然好，我想和你一起看遍世间风景，一起经历所有的美好。" style "jianxiang_text"
                text "李思琪：那我们下次一起去海边吧，看看日出，吹吹海风～" style "jianxiang_text"
                text "我：一言为定！" style "jianxiang_text"
                text "李思琪笑得眉眼弯弯，眼里的星光比晚霞还要耀眼。" style "jianxiang_text"
                text "夜色温柔，晚风轻扬，两颗心紧紧相依，未来的美好，正在慢慢展开。" style "jianxiang_text"
                text "—— 温柔相遇，温暖相伴，故事未完待续 ❤️ ——" style "jianxiang_title" size 20 xalign 0.5
            elif story_id == "end_protect":
                text "★ 岁岁相伴结局 · 完整剧情 ★" style "jianxiang_title" xalign 0.5
                text "黄昏的暮色温柔地笼罩着街道，路灯渐渐亮起，暖黄的光温柔又治愈。" style "jianxiang_text"
                text "李思琪：今天的一切都刚刚好，有阳光，有花香，还有你陪在我身边。" style "jianxiang_text"
                text "李思琪：我喜欢和你在一起的感觉，安稳又安心，不用害怕任何事，因为我知道你会一直护着我。" style "jianxiang_text"
                text "李思琪：以后的每一天，我都想和你这样，慢慢走，慢慢聊，慢慢相爱。" style "jianxiang_text"
                text "我：我也是，能遇见你，是我这辈子最幸运的事，我会一直陪着你，护着你。" style "jianxiang_text"
                text "李思琪轻轻靠在我的肩头，晚风拂过，吹动她的发丝，温柔又美好。" style "jianxiang_text"
                text "世间最幸福的事，莫过于有人陪你看遍人间烟火，有人护你岁岁年年安稳无忧。" style "jianxiang_text"
                text "—— 心意如初，岁岁相伴，故事未完待续 ❤️ ——" style "jianxiang_title" size 20 xalign 0.5
    
    textbutton "✕ 关闭" style "jianxiang_button_small" xalign 0.5 ypos 0.9 action Hide("story_view")

# ========== 微信风格短信聊天样式（匹配PS制作的气泡） ==========
style message_frame:
    padding (20, 15)
    xsize 600

# 李思琪的消息（白色气泡+浅灰描边）
style lsc_message is message_frame:
    background Frame("images/lsc_bubble.png", 25, 25)
    color "#333333"  # 深灰色文字
    size 24
    xalign 0.0
    bold False

# 我的消息（绿色气泡）
style player_message is message_frame:
    background Frame("images/my_bubble.png", 25, 25)
    color "#FFFFFF"  # 白色文字
    size 24
    xalign 1.0
    bold False

# ========== 续作开始 ==========
label sequel_start:
    # 重置持久化数据（如果需要）
    $ persistent.from_end = False
    
    scene black
    play music chengdu_bgm fadein 3.0
    
    # 开场：介绍成都（李思琪的城市）
    show skyline at bg_fullscreen with dissolve
    n "故事继续...距离上一次的甜蜜约会已经过去了一个月。"
    n "李思琪回到了她的家乡——成都，这座被誉为「天府之国」的城市。"
    
    show chengdu_kuanzhai at bg_fullscreen with dissolve
    n "宽窄巷子里飘着火锅的香味，锦里的红灯笼在晚风中轻轻摇曳。"
    n "熊猫基地里，圆滚滚的国宝们正悠闲地啃着竹叶..."
    
    show chengdu_teahouse at bg_fullscreen with dissolve
    n "而此刻的李思琪，正坐在一家老茶馆里，看着窗外淅淅沥沥的小雨。"
    n "她的手机屏幕亮着，显示着和你的聊天界面..."
    
    # 短信聊天界面
    call screen message_chat_scene
    
    # 玩家选择自己所在的城市
    label choose_city:
    scene black
    show map at bg_fullscreen with dissolve
    n "现在，请告诉我你居住的城市："
    
    $ player_city = ""  # 初始化变量为空
    call screen city_input_screen  # 调用输入屏幕
    
    scene black
    show map at bg_fullscreen
    n "你填写的城市: [player_city]"
    n "从[player_city]到成都，跨越千里..."
    n "但距离无法阻挡两颗彼此思念的心。"
        
    # 决定去成都
    label decide_to_visit:
        scene black
        show room at bg_fullscreen with dissolve
        n "几天后..."
        n "你终于有了一个难得的长假。"
        n "坐在窗前，你给李思琪发去了消息..."
        
        # 短信对话
        me "(打字中...) 思琪，我下周有5天假期，想去成都看看你。"
        lsc "真的吗？！太好了！(≧▽≦)"
        lsc "我来当你的导游！保证让你玩得开心～"
        me "那就这么说定了，我订明天的机票。"
        lsc "嗯！我在机场等你！记得带伞，成都最近常下雨。"
        me "好，明天见。"
        lsc "明天见！我已经开始期待了！"
        
    # 出发前往成都
    label journey_to_chengdu:
        scene black
        show train_scene at bg_fullscreen with dissolve
        play sound train_sound fadein 2.0
        
        n "第二天，你踏上了前往成都的旅程。"
        n "飞机穿越云层，火车掠过田野..."
        n "每一公里的缩短，都让心跳更快一分。"
        
        show chengdu_station at bg_fullscreen with dissolve
        n "成都东站，人流如织。"
        n "你拖着行李箱，在出站口张望着..."
        
        # 重逢场景
        scene black
        show chengdu_station at bg_fullscreen with dissolve
        show gouzi2 at gouzi2_style with dissolve
        play music sweet_date fadein 2.0
        
        lsc "这里！我在这里！"
        n "熟悉的声音从人群中传来。"
        n "李思琪挥舞着手臂，脸上洋溢着灿烂的笑容。"
        n "她今天穿了一件淡粉色的连衣裙，头发扎成了马尾，清新又可爱。"
        
        me "思琪！"
        lsc "欢迎来到成都！路上辛苦啦～"
        me "不辛苦，看到你就不辛苦了。"
        lsc "(*/ω＼*) 你、你还是这么会说话..."
        lsc "走吧，我先带你去酒店放行李，然后我们开始成都之旅！"
        
        jump day1_date

    # ========== 甜蜜约会第一天 ==========
    label day1_date:
        scene black
        show chengdu_panda at bg_fullscreen with dissolve
        
        n "第一站：成都大熊猫繁育研究基地"
        n "阳光透过竹林洒下斑驳的光影，空气中弥漫着竹叶的清香。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "快看快看！那只熊猫在打滚！好可爱啊！"
        me "确实很可爱...不过没你可爱。"
        lsc "诶？！(脸红) 突、突然说这种话..."
        
        n "李思琪害羞地低下头，但嘴角却忍不住上扬。"
        n "你们并肩走在竹林小道上，偶尔肩膀轻轻相碰。"
        
        lsc "你知道吗？熊猫其实很挑食的，它们只吃特定几种竹子。"
        me "就像我只喜欢特定的人一样。"
        lsc "...你今天怎么回事啦！(轻轻捶你)"
        
        # 午餐时间
        scene black
        show chuancai at bg_fullscreen with dissolve
        n "中午，你们来到一家地道的川菜馆。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "来成都一定要吃麻婆豆腐、夫妻肺片、还有...火锅！"
        lsc "不过你可能吃不了太辣，我点了微辣的。"
        me "你点的我都喜欢。"
        lsc "真是的...再这样我要害羞得吃不下饭了。"
        
        n "但其实，李思琪吃得比平时更多。"
        n "和你在一起的每一刻，都让她感到格外幸福。"
        
        jump day2_date

    # ========== 甜蜜约会第二天 ==========
    label day2_date:
        scene black
        show jinli at bg_fullscreen with dissolve
        
        n "第二天：锦里古街"
        n "红灯笼挂满街头，古色古香的建筑里飘出各种小吃的香气。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "这个糖油果子超好吃！啊——张嘴～"
        me "（张嘴）嗯...好甜。"
        lsc "对吧对吧！还有这个三大炮，你看师傅做得多熟练！"
        
        # 传统手工艺体验
        n "在一个糖画摊前，师傅正在用糖浆作画。"
        lsc "师傅，可以画两个小人吗？"
        n "师傅笑着点头，糖勺在石板上飞舞。"
        n "很快，两个并肩站着的小糖人就完成了。"
        
        lsc "这个是你，这个是我～"
        me "那要一直做好朋友呀。"
        lsc "...嗯。"
        n "李思琪轻轻把糖人往你手边靠了靠，指尖不小心碰到你的手指，立刻缩了回去，耳根微红。"
        
        # 许愿树
        scene black
        show chengdu_night at bg_fullscreen with dissolve
        n "傍晚，你们来到一棵挂满红绸的许愿树下。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "我们也写一个愿望吧！"
        n "你们各自在红绸上写下心愿，用力抛上树枝。"
        
        me "你写了什么愿望？"
        lsc "秘密～说出来就不灵了。"
        me "那我猜猜...是希望我们都身体健康，每天都开心？"
        lsc "！！！你、你怎么知道！"
        me "因为...我写的也是一样的愿望。"
        
        n "夜幕降临，锦里的灯笼全部亮起。"
        n "暖黄色的光映在李思琪的脸上，她的眼眸比星光更璀璨。"
        n "你们并肩站在许愿树下，肩膀轻轻靠在一起，谁都没有先挪开。"
        jump day3_date_rewrite

    # ========== 续作第三天（重写） ==========
    label day3_date_rewrite:
        scene black
        show chengdu_kuanzhai at bg_fullscreen with dissolve
        
        n "第三天：宽窄巷子"
        n "青石板路，灰砖黛瓦，这里汇聚了成都的悠闲与文艺。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "这里有家很特别的明信片店，我们可以寄给未来的自己。"
        
        # 寄给未来的明信片
        n "你们各自挑选了明信片，坐在窗边写信。"
        n "李思琪写得很认真，偶尔咬笔思考的样子格外可爱。"
        
        me "写了什么秘密吗？"
        lsc "不告诉你～"
        me "那我猜猜...是希望下次还能一起来成都？"
        lsc "才、才不是呢！"
        
        n "但她耳尖泛起的红色出卖了她。"
        n "你们把明信片投进“未来邮箱”，相约一年后再来取。"
        
        # 手作体验坊
        scene black
        show chengdu_craft_workshop at bg_fullscreen with dissolve
        n "巷子里有一家手工皮具体验坊。"
        lsc "我们来做一对钥匙扣吧！"
        
        n "在师傅的指导下，你们开始制作皮革钥匙扣。"
        n "你的是熊猫图案，她的是竹子图案。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "你看，我这里缝歪了..."
        me "没事，歪的也很可爱。"
        lsc "你又来了...总是说这种让人心跳的话。"
        
        n "制作过程中，你们的手指偶尔会碰到一起。"
        n "每一次触碰都让李思琪微微一顿，然后装作若无其事地继续。"
        
        # 交换礼物
        n "成品完成后，你们互相交换了钥匙扣。"
        lsc "这个给你...要好好保管哦。"
        me "我会天天带着的。那我的这个，你也要好好保管。"
        lsc "嗯！"
        
        # 傍晚的巷子
        scene black
        show knight at bg_fullscreen with dissolve
        play music sweet_date fadein 2.0
        
        n "傍晚时分，宽窄巷子的灯笼一盏盏亮起。"
        n "你们并肩走在石板路上，影子在灯光下拉长又缩短。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "明天你就要走了呢..."
        me "嗯，时间过得好快。"
        lsc "总觉得...还想和你多待一会儿。"
        
        n "她说完这句话，立刻加快了脚步，像是怕你听清一样。"
        n "但你听得清清楚楚。"
        
        me "那...我们再走一会儿吧。"
        lsc "好！"
        
        jump last_day_together

    # ========== 最后一天的暧昧时光（重写） ==========
    label last_day_together:
        scene black
        show chengdu_park at bg_fullscreen with dissolve
        
        n "最后一天的上午，你们来到一个安静的公园。"
        n "湖面上游着几只黑天鹅，柳枝在微风中轻摆。"
        
        show changyi at bg_fullscreen with dissolve
        lsc "那边的长椅看起来不错，我们去坐坐吧。"
        
        # 长椅上的对话
        n "你们在湖边的长椅上坐下，中间隔着微妙的距离。"
        n "不远不近，刚好能闻到对方身上淡淡的香气。"
        
        lsc "这几天...谢谢你陪我逛了这么多地方。"
        me "我才要谢谢你，带我体验了这么美好的成都。"
        
        lsc "其实...其实我有点担心。"
        me "担心什么？"
        
        lsc "担心你回去之后，我们就...就变回原来的样子了。"
        lsc "只在手机上聊天，很久才能见一次..."
        
        me "不会的。"
        n "你轻轻碰了碰她的手背。"
        me "我们不是说好了吗？要经常视频，要互相分享生活。"
        me "而且...我还会再来的。"
        
        lsc "...真的吗？"
        me "当然。有人还在等我带她吃遍全国的美食呢。"
        
        lsc "(*/ω＼*) 那你要说话算话..."
        
        # 微妙的身体接触
        n "一阵风吹过，李思琪的头发被吹乱了。"
        n "你下意识地伸手帮她整理了一下。"
        
        lsc "！"
        me "有片叶子..."
        
        n "其实并没有叶子。"
        n "但你们谁都没有说破这个小小的借口。"
        
        lsc "...谢谢。"
        me "不客气。"
        
        jump farewell_at_station

    # ========== 车站送别（重写） ==========
    label farewell_at_station:
        scene black
        show station_scene at bg_fullscreen with dissolve
        
        n "成都东站，离别的时候到了。"
        n "人群匆匆，广播里播放着列车的发车信息。"
        
        show gouzi2 at gouzi2_style with dissolve
        lsc "这个给你...路上吃。"
        
        n "她递给你一个纸袋，里面是她早上排队买的蛋烘糕。"
        lsc "是你喜欢的奶油肉松味...我记得的。"
        
        me "谢谢，你还记得..."
        lsc "当然记得啊。你的事，我都记得的。"
        
        n "说完这句话，她突然意识到自己说了什么，脸一下子红了。"
        lsc "我、我是说...作为朋友当然要记住朋友的喜好..."
        
        me "嗯，我知道。"
        n "你笑着点头，没有戳穿她的慌张。"
        
        # 欲言又止
        n "检票的时间快到了。"
        lsc "那个..."
        me "嗯？"
        
        lsc "路上小心..."
        lsc "到了...记得告诉我。"
        lsc "还有..."
        
        n "她张了张嘴，最后还是把话咽了回去。"
        lsc "没什么...下次见。"
        
        me "下次见。"
        
        # 临别的瞬间
        n "你转身走向检票口，走了几步又回头。"
        n "她还在原地，用力地朝你挥手。"
        
        lsc "一定要再来哦！"
        me "一定！"
        
        n "她的眼睛亮晶晶的，像是在强忍着什么情绪。"
        n "你们隔着人群相望，谁都没有先移开视线。"
        
        jump after_farewell

    # ========== 离别后的消息（重写） ==========
    label after_farewell:
        scene black
        show message_bg at bg_fullscreen with dissolve
        
        n "列车开动了，成都的灯火在窗外渐行渐远。"
        n "你打开手机，看到李思琪发来的消息。"
        
        # 消息对话（保留之前的短信界面，内容更新）
        call screen farewell_message_scene
        
        # 回家后的生活
        scene black
        show room at bg_fullscreen with dissolve
        
        n "回到自己的城市，生活似乎又回到了原来的轨道。"
        n "但有些东西，已经不一样了。"
        
        n "每天早上，你会收到她发来的早安。"
        n "每天晚上，你们会视频聊天，分享一天的趣事。"
        n "周末，你们会一起看同一部电影，隔着屏幕讨论剧情。"
        
        show chengdu_keychain at keychain_full_height
        n "你钥匙串上多了一个熊猫皮革钥匙扣。"
        n "你钥匙串上多了一个熊猫皮革钥匙扣。"
        n "每次看到它，都会想起成都的那几天。"
        n "想起她做钥匙扣时认真的侧脸，想起她害羞时的红晕..."
        
        # 新的约定
        show message_bg at bg_fullscreen with dissolve
        n "一个月后..."
        
        lsc "(视频通话中) 下个月我有假期，想去你的城市看看！"
        me "真的吗？！太好了！"
        lsc "嗯！该轮到你当我的导游啦～"
        me "保证完成任务！"
        
        lsc "对了...上次我们寄的明信片，要记得一年后一起去取哦。"
        me "当然，说好了的。"
        
        lsc "那就...下个月见？"
        me "下个月见。"
        
        n "屏幕那头的她笑得很甜。"
        n "你知道，这种微妙的、甜蜜的关系，还在继续。"
        n "不着急确定什么，不急着给关系贴标签。"
        n "就这样慢慢地，一步一步地，靠近彼此。"
        
        jump ambiguous_ending

    # ========== 暧昧开放式结局 ==========
    label ambiguous_ending:
        scene black
        show chengdu_memory_cg at cg_end_style
        
        n "—— 有些话不必说出口，心意早已明了。"
        n "—— 有些关系不必定义，陪伴就是最长情的告白。"
        n "—— 从成都到你的城市，从夏天到冬天。"
        n "—— 我们的故事，还在继续书写。"
        
        show text "—— 友情以上，恋人未满\n—— 最是暧昧动人时\n—— 甜蜜续章，未完待续 ❤️" with dissolve:
            xalign 0.5 yalign 0.5
        
        pause 5.0
        
        # 彩蛋：一年后的约定
        scene black
        show text "【彩蛋：一年后，成都，宽窄巷子】" with dissolve
        pause 2.0
        
        show chengdu_kuanzhai at bg_fullscreen with dissolve
        show gouzi2 at gouzi2_style with dissolve
        
        lsc "你还记得这个邮箱吗？"
        me "当然记得，我们寄给未来的明信片。"
        
        n "你们一起打开邮箱，取出一年前写下的明信片。"
        n "李思琪的脸微微泛红，把她的明信片藏到身后。"
        
        lsc "不给你看！"
        me "小气鬼～"
        
        n "但趁你不注意时，她把明信片偷偷塞进了你的口袋。"
        n "上面只写了一句话："
        
        n "「希望明年、后年、每一年，都能和你一起来取明信片。」" 
        
        pause 5.0
        $ persistent.from_end = True
        return

# ========== 新增屏幕 ==========
screen farewell_message_scene():
    tag menu
    modal True
    
    add "images/message_bg.png" at bg_fullscreen  # 背景铺满全屏
    
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20
        
        # 列车上的消息
        frame:
            style "player_message"
            text "我上车了，蛋烘糕很好吃，谢谢。"
        
        frame:
            style "lsc_message"
            text "那就好...路上注意安全。"
        
        frame:
            style "lsc_message"
            text "下次你来的时候，我带你去吃更好吃的！"
        
        frame:
            style "player_message"
            text "一言为定。还有...这几天我很开心。"
        
        frame:
            style "lsc_message"
            text "我也是...(｡･ω･｡)"
        
        frame:
            style "lsc_message"
            text "等你到家了，我们再视频吧..."
        
        # 继续按钮
        textbutton "继续" style "jianxiang_button" xalign 0.5 action Return()

# ========== 城市输入屏幕（替换原来的选择列表） ==========
# ========== 城市输入屏幕（修复版，无无效API调用） ==========
screen city_input_screen():
    tag menu
    modal True
    
    add "images/map.png" at bg_fullscreen
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 300
        background "#ffffffee"
        padding (30, 30)
        
        vbox:
            spacing 20
            xalign 0.5
            yalign 0.5
            
            text "请输入你居住的城市" style "jianxiang_title" xalign 0.5 color "#f496c8"
            text "例如: 北京、上海、成都..." style "jianxiang_text" xalign 0.5 color "#666666"
            
            # 输入框直接绑定到 player_city 变量
            input:
                value VariableInputValue("player_city")
                style "jianxiang_button"
                xsize 400
                color "#333333"
                default ""
                focus True
            
            # 确认按钮：直接检查变量是否为空，无需调用 get_widget_value
            textbutton "确认" style "jianxiang_button_close" xalign 0.5:
                action Return()
                sensitive (player_city.strip() != "")

screen message_chat_scene():
    tag menu
    modal True
    
    add "images/message_bg.png" at bg_fullscreen  # 背景铺满全屏
    
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20
        
        # 李思琪的消息
        frame:
            style "lsc_message"
            text "今天成都下雨了，你在的城市天气怎么样？"
        
        # 玩家的消息
        frame:
            style "player_message"
            text "我这边阳光很好，不过有点想你了。"
        
        # 李思琪的消息
        frame:
            style "lsc_message"
            text "(*/ω＼*) 我也是..."
        
        # 继续按钮
        textbutton "继续" style "jianxiang_button" xalign 0.5 action Return()

screen heartbeat_effect():
    zorder 100
    
    # 心跳动画
    add "images/heartbeat.png" at heartbeat_anim

# ========== 美化版主菜单 ==========
screen navigation():
    vbox:
        style_prefix "navigation"
        xpos 0.05
        ypos 0.2
        
        # 标题
        text "李思琪的故事" style "main_menu_title":
            xalign 0.5
        
        # 剧情选择
        vbox:
            spacing 10
            xalign 0.5
            
            # 第一部
            textbutton _("第1章：天津初遇") action Start()
            
            # 第二部
            textbutton _("第2章：成都重逢") action Start("sequel_start")
        
        # 系统功能
        vbox:
            spacing 5
            xalign 0.5
            ypos 0.6
            
            textbutton _("📚 鉴赏室") action ShowMenu("cg_gallery")
            textbutton _("⚙️ 设置") action ShowMenu("preferences")
            textbutton _("ℹ️ 关于") action ShowMenu("about")
            textbutton _("🚪 退出") action Quit(confirm=True)

# 主菜单标题样式
style main_menu_title:
    size 36
    color "#febedf"
    bold False  # 取消粗体
    xalign 0.5
    yalign 0.1

# 菜单分隔线样式
style menu_divider:
    color "#febedf"
    size 20
    xalign 0.5