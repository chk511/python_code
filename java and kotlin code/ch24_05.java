package ch24_05;

import java.util.*;
import java.util.function.Consumer;

public class ch24_05 {
	public static void main(String[] args) {
		// 建立
		ArrayList<String> arraylis = new ArrayList<>();
		// add
		arraylis.add("aaa");
		arraylis.add("bbb");
		arraylis.add("ccc");
		arraylis.add(1, "eeee");
		System.out.println("contents:" + arraylis);
		System.out.println("size of arraylist:" + arraylis.size());

		// 修改
		arraylis.set(0, "ddd");
		System.out.println("contents:" + arraylis);

		// 刪除
//				arraylis.remove("bbb");
//				System.out.println("contents:"+arraylis);
//				arraylis.remove(0);
//				System.out.println("contents:"+arraylis);

		// 走訪
		// for
		System.out.println(".....1......");
		for (int i = 0; i < arraylis.size(); i++) {
			System.out.println(arraylis.get(i));
		}
		// foreach
		System.out.println(".....2......");
		for (String str : arraylis) {
			System.out.println(str);
		}
		// forEach()
		System.out.println(".....3......");
		arraylis.forEach(new Consumer<String>() {
			@Override
			public void accept(String t) {
				System.out.println(t);
			}
		});
		System.out.println(".....4......");
		// lambda語法
		arraylis.forEach((t) -> {
			System.out.println(t);
		});
		// or
		System.out.println(".....5......");
		arraylis.forEach((t) -> System.out.println(t));
		
		//::語法，因為在String的類別中有toString()方法，所以可以用::
		System.out.println(".....6......");
		//若println方法可以直接處理一個變數，即可用::改寫
		arraylis.forEach(System.out::println);

	}

}
