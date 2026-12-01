package ch24_13;

import java.util.*;
import java.util.function.BiConsumer;
public class ch24_13 {
	public static void main(String[] args) {
		HashMap<Integer, String> map = new HashMap<Integer, String>();
		//新增
		map.put(105, "明新科大");
		map.put(102, "台灣科大");
		map.put(103, "台北科大");
		map.put(104, "清華大學");
		System.out.println("....1.....");
		System.out.println("HashMap內容     : " + map);		

		//修改
		map.put(101,"aaaaa");
		System.out.println("....2.....");
		System.out.println("HashMap內容     : " + map);
		
		//刪除
		map.remove(103);							// 刪除鍵值103
		//map.clear();								// 刪除所有元素
		System.out.println("....3.....");
		System.out.println("HashMap內容     : " + map);
		
		//取值
		System.out.println("....4.....");
		System.out.println(map.get(104));

		//走訪
		System.out.println("....5.....");
		
		//Map.Entry<Integer, String> 是一個static interface 
		//entrySet Returns a Set view of the mappings contained in this map.
		//
		for (Map.Entry<Integer, String> entry:map.entrySet()) {
			Integer key = entry.getKey();
			String value = entry.getValue();
			System.out.println(key + " " + value);
		}
			
		///////////////////////////
		HashMap<String, String> map2 = new HashMap<String, String>();
		
		map2.put("a101", "marry");
		map2.put("a102", "bill");
		map2.put("a103", "natasha");
		map2.put("a104", "joe");
		System.out.println("....6.....");
		for (Map.Entry<String, String> entry:map2.entrySet()) {
			String key = entry.getKey();
			String value = entry.getValue();
			System.out.println(key + " " + value);
		}

		//其它功能
		System.out.println("....7.....");
		System.out.println("HashMap元素個數 : " + map.size());
		System.out.println("HashMap是空的   : " + map.isEmpty());
		System.out.println("HashMap包含101  : " + map.containsKey(101));
		
		
		//可以寫成，Object，表示可以存任何物件的資料型態
		HashMap<Object, Object> map3 = new HashMap<Object, Object>();
		map3.put("a101", "marry");
		map3.put("a102", "bill");
		map3.put("a103", "natasha");
		map3.put("a104", 444);
		
		System.out.println("....8.....");
		for (Map.Entry<Object, Object> entry:map3.entrySet()) {
			Object key = entry.getKey();
			Object value = entry.getValue();
			System.out.println(key + " " + value);
		}
		
		//使用Java 8 forEach()
		System.out.println("....9.....");
		map3.forEach(new BiConsumer<Object, Object>() {
			@Override
			public void accept(Object t, Object u) {
				System.out.println(t + " " + u);
			}
		});
		
		//使用Java 8 forEach() 搭配 Lambda語法
		System.out.println("....10.....");
		map3.forEach((t,u)->{
			System.out.println(t + " " + u);
		});
		
		//or
		System.out.println("....11.....");
		map3.forEach((t,u)->System.out.println(t + " " + u));
		
		//println方法無法直接處理二個變數，不可用::改寫
		
		
		
		//在Java 8的Map介面新增了forEach()方法，接收的參數為BiConsumer介面的實作，
		//而BiConsumer是只有一個抽象方法(accept(T t, U u))的Functional Interface，
		//所以可以用Lambda語法改寫。
		
		//reference
		//https://docs.oracle.com/javase/8/docs/api/java/util/Map.html
		//https://dotblogs.com.tw/duke/2019/11/22/223546
		//https://matthung0807.blogspot.com/2017/12/java-8-lambda-map-foreach.html
		
	}
}
