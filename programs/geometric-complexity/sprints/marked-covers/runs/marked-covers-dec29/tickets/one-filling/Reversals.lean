import Std

/- The auxiliary Fox computation for the middle of the plat, over the integers.
   A tag is a strand's position at the beginning of ONE reversal. Crossings in
   that reversal always swap an increasing pair of tags. -/
namespace OneFilling

abbrev Wire := Nat × Int

def under (a b : Wire) : Wire := (a.1, 2 * b.2 - a.2)

@[simp] theorem under_tag (a b : Wire) : (under a b).1 = a.1 := rfl

theorem slide (a b c : Wire) :
    under (under a b) c = under (under a c) (under b c) := by
  simp [under]
  omega

-- Move a wire under all the higher tags at the front of a descending list.
def push (a : Wire) : List Wire → List Wire
  | [] => [a]
  | b :: bs =>
    if a.1 < b.1 then b :: push (under a b) bs else a :: b :: bs

def sortDown : List Wire → List Wire
  | [] => []
  | a :: l => push a (sortDown l)

theorem exchange (a b : Wire) (h : a.1 < b.1) (l : List Wire) :
    push a (push b l) = push b (push (under a b) l) := by
  induction l generalizing a b with
  | nil => simp [push, h, Nat.not_lt.mpr (Nat.le_of_lt h)]
  | cons c l ih =>
    by_cases hbc : b.1 < c.1
    · have hac := Nat.lt_trans h hbc
      simp only [push, hbc, hac, under_tag, if_true]
      rw [ih (under a c) (under b c) h, ← slide]
    · by_cases hac : a.1 < c.1
      · simp [push, h, hac, hbc]
      · simp [push, h, hac, hbc, Nat.not_lt.mpr (Nat.le_of_lt h)]

theorem local_exchange (a b : Wire) (h : a.1 < b.1) (u v : List Wire) :
    sortDown (u ++ a :: b :: v) = sortDown (u ++ b :: under a b :: v) := by
  induction u with
  | nil => exact exchange a b h (sortDown v)
  | cons c u ih => simp only [List.cons_append, sortDown, ih]

inductive Moves : List Nat → List Wire → List Wire → Prop where
  | done (x) : Moves [] x x
  | step {w : List Nat} {a b : Wire} {u v z : List Wire} (h : a.1 < b.1)
      (tail : Moves w (u ++ b :: under a b :: v) z) :
      Moves (u.length :: w) (u ++ a :: b :: v) z

theorem Moves.invariant {w x y} (p : Moves w x y) : sortDown x = sortDown y := by
  induction p with
  | done => rfl
  | step h _ ih => exact (local_exchange _ _ h _ _).trans ih

abbrev Rising (l : List Wire) := l.Pairwise (fun a b => a.1 < b.1)
abbrev Falling (l : List Wire) := l.Pairwise (fun a b => b.1 < a.1)

theorem sorted {l : List Wire} (h : Falling l) : sortDown l = l := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    obtain ⟨hp, ht⟩ := List.pairwise_cons.mp h
    rw [sortDown, ih ht]
    cases l with
    | nil => rfl
    | cons b l =>
      have hba := hp b (by simp)
      simp [push, Nat.not_lt.mpr (Nat.le_of_lt hba)]

def Above (k : Nat) (l : List Wire) := ∀ a ∈ l, k < a.1

@[simp] theorem above_cons (k : Nat) (a : Wire) (l : List Wire) :
    Above k (a :: l) ↔ k < a.1 ∧ Above k l := by
  simp [Above]

theorem push_above {k : Nat} {a : Wire} {l : List Wire}
    (ha : k < a.1) (hl : Above k l) : Above k (push a l) := by
  induction l generalizing a with
  | nil => simp [push, Above, ha]
  | cons b l ih =>
    obtain ⟨hb, ht⟩ := (above_cons ..).mp hl
    rw [push]
    split
    · exact (above_cons ..).mpr ⟨hb, ih (a := under a b) ha ht⟩
    · exact (above_cons ..).mpr ⟨ha, hl⟩

theorem sort_above {k : Nat} {l : List Wire} (hl : Above k l) :
    Above k (sortDown l) := by
  induction l with
  | nil => exact hl
  | cons a l ih =>
    obtain ⟨ha, ht⟩ := (above_cons ..).mp hl
    exact push_above ha (ih ht)

-- Fox transport under an ordered list of overpasses.
def sweep : Int → List Int → Int
  | x, [] => x
  | x, y :: ys => sweep (2 * y - x) ys

def reversal : List Int → List Int
  | [] => []
  | x :: xs => reversal xs ++ [sweep x xs]

theorem push_colors {a : Wire} {l : List Wire} (h : Above a.1 l) :
    (push a l).map Prod.snd = l.map Prod.snd ++ [sweep a.2 (l.map Prod.snd)] := by
  induction l generalizing a with
  | nil => rfl
  | cons b l ih =>
    obtain ⟨hab, ht⟩ := (above_cons ..).mp h
    simp only [push, hab, if_true, List.map_cons, List.cons_append, sweep]
    rw [ih (a := under a b) ht]
    rfl

theorem sweep_last (x y : Int) (l : List Int) :
    sweep x (l ++ [y]) = 2 * y - sweep x l := by
  induction l generalizing x with
  | nil => rfl
  | cons b l ih => exact ih _

theorem sweep_linear (x y : Int) (l : List Int) :
    sweep (2 * y - x) l = 2 * sweep y l - sweep x l := by
  induction l generalizing x y with
  | nil => rfl
  | cons z l ih =>
    simp only [sweep]
    rw [show 2 * z - (2 * y - x) = 2 * (2 * z - y) - (2 * z - x) by omega, ih]

theorem sweep_reversal (x : Int) (l : List Int) :
    sweep x (reversal l) = sweep x l := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [reversal, sweep_last, ih, sweep, sweep_linear]

theorem sorted_colors {l : List Wire} (h : Rising l) :
    (sortDown l).map Prod.snd = reversal (l.map Prod.snd) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    obtain ⟨ha, hl⟩ := List.pairwise_cons.mp h
    rw [sortDown, push_colors (a := a) (sort_above ha), ih hl, sweep_reversal]
    rfl

theorem colors {w x y} (hi : Rising x) (p : Moves w x y) (ho : Falling y) :
    y.map Prod.snd = reversal (x.map Prod.snd) := by
  have h : sortDown x = y := p.invariant.trans (sorted ho)
  exact h ▸ sorted_colors hi

theorem reversal_last (x : Int) (l : List Int) :
    reversal (l ++ [x]) = x :: (reversal l).map (fun z => 2 * x - z) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.cons_append, reversal, ih, sweep_last, List.map_append,
      List.map_cons, List.map_nil]

theorem twice (l : List Int) :
    reversal (reversal l) = l.map (fun x => sweep x l) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [reversal, reversal_last, ih, List.map_cons, List.map_map]
    simp only [sweep, sweep_linear, Function.comp_def]
    congr 1
    omega

def alt : List Int → Int
  | [] => 0
  | a :: l => a - alt l

theorem sweep_formula (x : Int) (l : List Int) :
    sweep x l = if l.length % 2 = 0 then x - 2 * alt l else 2 * alt l - x := by
  induction l generalizing x with
  | nil => simp [alt, sweep]
  | cons a l ih =>
    rw [sweep, ih, List.length_cons, alt]
    split <;> split <;> omega

/-- Re-tag by current position between the two positive reversals.
    The colors return pointwise on even lists with zero alternating sum. -/
theorem center {w z} {x y u v : List Wire} (hx : Rising x) (p : Moves w x y) (hy : Falling y)
    (reset : u.map Prod.snd = y.map Prod.snd)
    (hu : Rising u) (r : Moves z u v) (hv : Falling v)
    (even : x.length % 2 = 0) (zero : alt (x.map Prod.snd) = 0) :
    v.map Prod.snd = x.map Prod.snd := by
  rw [colors hu r hv, reset, colors hx p hy, twice]
  have identity : (fun a => sweep a (x.map Prod.snd)) = id := by
    funext a
    simp [sweep_formula, even, zero]
  rw [identity, List.map_id]

#print axioms center

-- The rest of the calculation uses zero-based indices. A slot outside a
-- list acts trivially, keeping these definitions total.
abbrev Slot := Nat × Int

def twist : Nat → Int → List Int → List Int
  | 0, h, a :: b :: l => (a + h * (b - a)) :: (b + h * (b - a)) :: l
  | i+1, h, a :: l => a :: twist i h l
  | _, _, l => l

def run : List Slot → List Int → List Int
  | [], x => x
  | (i, h) :: w, x => run w (twist i h x)

theorem run_append (w z : List Slot) (l : List Int) :
    run (w ++ z) l = run z (run w l) := by
  induction w generalizing l with
  | nil => rfl
  | cons s w ih => exact ih _

theorem at_pair (u v : List Wire) (a b : Wire) :
    twist u.length 1 ((u ++ a :: b :: v).map Prod.snd) =
      (u ++ b :: under a b :: v).map Prod.snd := by
  induction u with
  | nil =>
    simp [twist, under]
    omega
  | cons c u ih => simp only [List.cons_append, List.map_cons, List.length_cons, twist, ih]

def layerWord (e : Int) (indices : List Nat) : List Slot :=
  indices.map (fun i => (i, e))

theorem Moves.run_word {w x y} (p : Moves w x y) :
    run (layerWord 1 w) (x.map Prod.snd) = y.map Prod.snd := by
  induction p with
  | done => rfl
  | step h _ ih =>
    simp only [layerWord, List.map_cons, run, at_pair]
    exact ih

theorem twist_add (i : Nat) (e f : Int) (l : List Int) :
    twist i f (twist i e l) = twist i (e + f) l := by
  induction i generalizing l with
  | zero =>
    match l with
    | [] | [_] => rfl
    | a :: b :: l =>
      have d : b + e * (b - a) - (a + e * (b - a)) = b - a := by omega
      simp only [twist, d, Int.add_mul, Int.add_assoc]
  | succ i ih =>
    cases l with
    | nil => rfl
    | cons a l => simp only [twist, ih]

@[simp] theorem twist_zero (i : Nat) (l : List Int) : twist i 0 l = l := by
  induction i generalizing l with
  | zero =>
    match l with
    | [] | [_] => rfl
    | a :: b :: l => simp [twist]
  | succ i ih =>
    cases l with
    | nil => rfl
    | cons a l => simp only [twist, ih]

theorem twist_balance (i : Nat) (e : Int) (l : List Int) :
    (twist i e l).length = l.length ∧ alt (twist i e l) = alt l := by
  induction i generalizing l with
  | zero =>
    match l with
    | [] | [_] => exact ⟨rfl, rfl⟩
    | a :: b :: l =>
      simp [twist, alt]
      omega
  | succ i ih =>
    cases l with
    | nil => exact ⟨rfl, rfl⟩
    | cons a l => simp [twist, alt, (ih l).1, (ih l).2]

theorem run_balance (w : List Slot) (l : List Int) :
    (run w l).length = l.length ∧ alt (run w l) = alt l := by
  induction w generalizing l with
  | nil => exact ⟨rfl, rfl⟩
  | cons s w ih =>
    have h := twist_balance s.1 s.2 l
    have k := ih (twist s.1 s.2 l)
    exact ⟨k.1.trans h.1, k.2.trans h.2⟩

def red (q : Int) (l : List Int) := l.map (fun a => a % q)

theorem mod_update {a b c d e f q : Int}
    (ha : a % q = c % q) (hb : b % q = d % q) (he : e % q = f % q) :
    (a + e * (b - a)) % q = (c + f * (d - c)) % q ∧
    (b + e * (b - a)) % q = (d + f * (d - c)) % q := by
  have hm : e * (b - a) % q = f * (d - c) % q := by
    rw [Int.mul_emod, Int.mul_emod f, Int.sub_emod, Int.sub_emod d, he, ha, hb]
  constructor
  · rw [Int.add_emod, Int.add_emod c, hm, ha]
  · rw [Int.add_emod, Int.add_emod d, hm, hb]

theorem twist_mod {q e f : Int} {x y : List Int} (i : Nat)
    (he : e % q = f % q) (h : red q x = red q y) :
    red q (twist i e x) = red q (twist i f y) := by
  induction i generalizing x y with
  | zero =>
    match x, y with
    | a :: b :: l, c :: d :: r =>
      simp only [red, List.map_cons, List.cons.injEq] at h
      obtain ⟨ha, hb⟩ := mod_update h.1 h.2.1 he
      simp only [red, twist, List.map_cons, ha, hb, h.2.2]
    | [], [] | [_], [_] => exact h
    | [], _ :: _ | _ :: _, [] | [_], _ :: _ :: _ | _ :: _ :: _, [_] =>
      simp [red] at h
  | succ i ih =>
    cases x <;> cases y <;> simp only [twist, red, List.map_nil, List.map_cons,
      List.cons.injEq, reduceCtorEq] at h ⊢
    exact ⟨h.1, ih h.2⟩

theorem run_mod {q : Int} {x y : List Int} (w : List Slot) (h : red q x = red q y) :
    red q (run w x) = red q (run w y) := by
  induction w generalizing x y with
  | nil => exact h
  | cons s w ih => exact ih (twist_mod s.1 (e := s.2) rfl h)

def front (p : Int) (w : List Slot) :=
  w.map (fun s => (s.1, 4 * p + s.2))

def back (p : Int) (w : List Slot) :=
  w.reverse.map (fun s => (s.1, (2 * s.2 - 4) * p))

theorem mirrored (p : Int) (w : List Slot) (l : List Int) :
    red (2 * p + 1) (run (back p w) (run (front p w) l)) = red (2 * p + 1) l := by
  induction w generalizing l with
  | nil => rfl
  | cons s w ih =>
    obtain ⟨i, e⟩ := s
    have h : (4 * p + e + (2 * e - 4) * p) % (2 * p + 1) = 0 % (2 * p + 1) := by
      have eq : 4 * p + e + (2 * e - 4) * p = 0 + (2 * p + 1) * e := by
        rw [Int.sub_mul, Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_comm e p]
        omega
      rw [eq, Int.add_mul_emod_self_left]
    have hz : red (2 * p + 1) (twist i (4 * p + e + (2 * e - 4) * p) l) =
        red (2 * p + 1) l := by
      simpa only [twist_zero] using twist_mod (x := l) (y := l) i h rfl
    simp only [front, back, List.reverse_cons, List.map_cons, List.map_append,
      List.map_nil, run_append, run]
    refine Eq.trans (twist_mod i rfl (ih (twist i (4 * p + e) l))) ?_
    rw [twist_add]
    exact hz

theorem middle_mod (p : Int) (indices : List Nat) {x y : List Int}
    (h : red (2 * p + 1) x = red (2 * p + 1) y) :
    red (2 * p + 1) (run (layerWord (-2 * p) indices) x) =
    red (2 * p + 1) (run (layerWord 1 indices) y) := by
  induction indices generalizing x y with
  | nil => exact h
  | cons i w ih =>
    have he : -2 * p % (2 * p + 1) = 1 % (2 * p + 1) := by
      have eq : -2 * p = 1 + (2 * p + 1) * (-1) := by omega
      rw [eq, Int.add_mul_emod_self_left]
    exact ih (twist_mod i he h)

def caps : List Int → List Int
  | [] => []
  | a :: t => a :: a :: caps t

theorem caps_balance (l : List Int) : (caps l).length % 2 = 0 ∧ alt (caps l) = 0 := by
  induction l with
  | nil => exact ⟨rfl, rfl⟩
  | cons a l ih =>
    simp only [caps, List.length_cons, alt]
    omega

/-- In slot order the two wings are reflected. In the center use two
    unmerged layers at the seam. Slots on distinct pairs in one layer commute,
    and twist_add combines the adjacent seam contributions. -/
theorem restored (p : Int) (w : List Slot) (l : List Int) {c d : List Nat}
    {x y u v : List Wire} (entry : x.map Prod.snd = run (front p w) (caps l))
    (hx : Rising x) (first : Moves c x y) (hy : Falling y)
    (reset : u.map Prod.snd = y.map Prod.snd)
    (hu : Rising u) (second : Moves d u v) (hv : Falling v) :
    red (2 * p + 1) (run (front p w ++ layerWord (-2 * p) (c ++ d) ++ back p w) (caps l)) =
      red (2 * p + 1) (caps l) := by
  obtain ⟨hlen, halt⟩ := run_balance (front p w) (caps l)
  rw [← entry, List.length_map] at hlen
  rw [← entry] at halt
  have hh := caps_balance l
  have ret := center hx first hy reset hu second hv (by omega) (halt.trans hh.2)
  have full : run (layerWord 1 (c ++ d)) (x.map Prod.snd) = x.map Prod.snd := by
    rw [show layerWord 1 (c ++ d) = layerWord 1 c ++ layerWord 1 d from List.map_append,
      run_append, first.run_word, ← reset, second.run_word, ret]
  rw [run_append, run_append]
  refine Eq.trans (run_mod (back p w) ?_) (mirrored p w (caps l))
  rw [← entry]
  exact (middle_mod (x := x.map Prod.snd) (y := x.map Prod.snd) p (c ++ d) rfl).trans
    (congrArg (red (2 * p + 1)) full)

#print axioms restored

theorem disjoint (i j : Nat) (e f : Int) (x : List Int) (h : i + 2 ≤ j) :
    twist i e (twist j f x) = twist j f (twist i e x) := by
  induction i generalizing j x with
  | zero =>
    match j with
    | 0 | 1 => omega
    | _ + 2 =>
      match x with
      | [] | [_] | _ :: _ :: _ => rfl
  | succ i ih =>
    match j, x with
    | 0, _ => omega
    | _ + 1, [] => rfl
    | j + 1, a :: l =>
      simp only [twist, ih j l (by omega)]

theorem merge (i : Nat) (p : Int) (x : List Int) :
    twist i (-2 * p) (twist i (-2 * p) x) = twist i (-4 * p) x := by
  rw [twist_add, show -2 * p + -2 * p = -4 * p by omega]

#print axioms disjoint
#print axioms merge

end OneFilling
