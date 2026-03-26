import FreeSimpleGUI as FSG
import zipper

label1 = FSG.Text("Select file to compress:", background_color="black")
input1 = FSG.Input()
choose_button1 = FSG.FilesBrowse("Select")

label2 = FSG.Text("Select destination folder:", background_color="black")
input2 = FSG.Input()
choose_button2 = FSG.FolderBrowse("Select")

add_button = FSG.Button("Add to compress")

compress_button = FSG.Button("Compress")

output_label = FSG.Text(key="output", text_color = "green", background_color = "black")

window = FSG.Window("tsutsumu", layout = [[label1, input1, choose_button1, add_button],
                                              [label2, input2, choose_button2],
                                              [compress_button, output_label]], background_color = "black")

compress_list = []
while True:
    event, values = window.read()
    match event:
        case "Add to compress":
            compress_list.append(values["Select"])
        case "Compress":
            compress_location = values["Select0"]
            zipper.make_archive(compress_list, compress_location)
            window["output"].update(value="Compression completed!")
        case FSG.WIN_CLOSED:
            break
window.close()