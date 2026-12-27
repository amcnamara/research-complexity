import Std

/- A finite chain of nonempty, distinct row neighborhoods. A nonempty
   twin-free column side has exactly one member per cut. -/
namespace Incidence

variable {X Y : Type}

def Sub (e : X → Y → Prop) (a b : X) : Prop := ∀ y, e a y → e b y

theorem refl (e : X → Y → Prop) (a : X) : Sub e a a := fun _ h => h

theorem trans {e : X → Y → Prop} {a b c : X} (ab : Sub e a b) (bc : Sub e b c) :
    Sub e a c := fun y h => bc y (ab y h)

-- A finite nonempty subset of a total preorder has a first element.
theorem first (le : X → X → Prop) (total : ∀ a b, le a b ∨ le b a)
    (step : ∀ a b c, le a b → le b c → le a c)
    (p : X → Prop) (xs : List X) (some : ∃ a ∈ xs, p a) :
    ∃ a, p a ∧ ∀ b ∈ xs, p b → le a b := by
  classical
  induction xs with
  | nil => simp at some
  | cons x xs ih =>
    by_cases tail : ∃ a ∈ xs, p a
    · obtain ⟨a, pa, low⟩ := ih tail
      by_cases hx : p x ∧ le x a
      · refine ⟨x, hx.1, ?_⟩
        intro b hb pb
        rcases List.mem_cons.mp hb with rfl | h
        · exact (total b b).elim id id
        · exact step x a b hx.2 (low b h pb)
      · refine ⟨a, pa, ?_⟩
        intro b hb pb
        rcases List.mem_cons.mp hb with rfl | h
        · exact (total a b).resolve_right (fun g => hx ⟨pb, g⟩)
        · exact low b h pb
    · obtain ⟨a, ha, pa⟩ := some
      rcases List.mem_cons.mp ha with rfl | h
      · refine ⟨a, pa, ?_⟩
        intro b hb pb
        rcases List.mem_cons.mp hb with rfl | h
        · exact (total b b).elim id id
        · exact False.elim (tail ⟨b, h, pb⟩)
      · exact False.elim (tail ⟨a, h, pa⟩)

structure Chain (e : X → Y → Prop) : Prop where
  comparable : ∀ a b, Sub e a b ∨ Sub e b a
  distinctRows : ∀ a b, Sub e a b → Sub e b a → a = b
  distinctCols : ∀ u v, (∀ x, e x u ↔ e x v) → u = v
  row : ∀ a, ∃ y, e a y
  col : ∀ y, ∃ a, e a y

def Cut (e : X → Y → Prop) (a : X) (y : Y) : Prop :=
  ∀ b, e b y ↔ Sub e a b

theorem rowCut {e : X → Y → Prop} (c : Chain e)
    (xs : List X) (cover : ∀ a, a ∈ xs) (a : X) : ∃ y, Cut e a y := by
  classical
  -- Find an entry not present in any strictly earlier row.
  have fresh : ∃ y, e a y ∧ ∀ b, ¬ Sub e a b → ¬ e b y := by
    by_cases earlier : ∃ b ∈ xs, ¬ Sub e a b
    · obtain ⟨b, lt, largest⟩ := first (fun i j => Sub e j i)
        (fun i j => c.comparable j i) (fun _ _ _ u v => trans v u)
        (fun i => ¬ Sub e a i) xs earlier
      have diff : ∃ y, e a y ∧ ¬e b y := by
        apply Classical.byContradiction
        intro h
        exact lt (fun y ay => Classical.byContradiction (fun n => h ⟨y, ay, n⟩))
      obtain ⟨y, ay, by'⟩ := diff
      exact ⟨y, ay, fun d hd dy => by' (largest d (cover d) hd y dy)⟩
    · obtain ⟨y, ay⟩ := c.row a
      exact ⟨y, ay, fun b h => False.elim (earlier ⟨b, cover b, h⟩)⟩
  obtain ⟨y, ay, hy⟩ := fresh
  refine ⟨y, fun b => ⟨?_, fun ab => ab y ay⟩⟩
  exact fun by' => Classical.byContradiction (fun n => hy b n by')

theorem colCut {e : X → Y → Prop} (c : Chain e)
    (xs : List X) (cover : ∀ a, a ∈ xs) (y : Y) : ∃ a, Cut e a y := by
  obtain ⟨b, by'⟩ := c.col y
  obtain ⟨a, ay, low⟩ := first (Sub e) c.comparable (fun _ _ _ => trans)
      (fun z => e z y) xs ⟨b, cover b, by'⟩
  exact ⟨a, fun x => ⟨low x (cover x), fun ax => ax y ay⟩⟩

theorem uniqueCol {e : X → Y → Prop} (c : Chain e) {a : X} {y z : Y}
    (hy : Cut e a y) (hz : Cut e a z) : y = z :=
  c.distinctCols y z fun b => (hy b).trans (hz b).symm

theorem uniqueRow {e : X → Y → Prop} (c : Chain e) {a b : X} {y : Y}
    (ha : Cut e a y) (hb : Cut e b y) : a = b :=
  c.distinctRows a b ((ha b).mp ((hb b).mpr (refl e b)))
    ((hb a).mp ((ha a).mpr (refl e a)))

-- At a fixed pin the unary test next ranges over all later rows.
-- The formula on the left can bind x locally inside the test for y.
theorem least {e : X → Y → Prop} (next : X → Prop) (x : X) :
    (next x ∧ ∀ y, e x y → ∀ x, next x → e x y) ↔
    (next x ∧ ∀ z, next z → Sub e x z) :=
  ⟨fun h => ⟨h.1, fun z hz y xy => h.2 y xy z hz⟩,
   fun h => ⟨h.1, fun y xy z hz => h.2 z hz y xy⟩⟩

theorem greatest {e : X → Y → Prop} (prior : X → Prop) (x : X) :
    (prior x ∧ ∀ y, (∃ x, prior x ∧ e x y) → e x y) ↔
    (prior x ∧ ∀ z, prior z → Sub e z x) := by
  constructor
  · exact fun h => ⟨h.1, fun z hz y zy => h.2 y ⟨z, hz, zy⟩⟩
  · rintro ⟨hx, h⟩
    exact ⟨hx, fun y ⟨z, hz, zy⟩ => h z hz y zy⟩

#print axioms rowCut
#print axioms colCut
#print axioms uniqueCol
#print axioms uniqueRow
#print axioms least
#print axioms greatest

end Incidence
