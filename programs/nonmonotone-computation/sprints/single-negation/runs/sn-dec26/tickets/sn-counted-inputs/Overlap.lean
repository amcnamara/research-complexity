import Std

/-! The square projections, collisions in both directions in (6), and
    the finite union behind (10). The label and projection counts can
    use a list with repetitions to represent a common denominator. -/
namespace CountedOrder
open Classical
section Square

variable {Row Col : Type}
abbrev Grid (Row Col : Type) := Row → Col → Prop
def decode (v : Grid Row Col) := ∃ r, ∀ c, v r c
def fill (x : Grid Row Col) (r : Row) (b : Prop) : Grid Row Col :=
  fun s c => x s c ∨ (s = r ∧ b)
def omitCell (c : Grid Row Col) (f : Row → Col) (b : Prop) : Grid Row Col :=
  fun r a => ¬c r a ∧ (f r ≠ a ∨ b)

theorem monotone (v w : Grid Row Col) (h : ∀ r c, v r c → w r c) :
    decode v → decode w := by
  rintro ⟨r,hr⟩
  exact ⟨r,fun c => h r c (hr c)⟩

-- The pigeonhole conditions follow when the label is smaller than
-- either dimension. The chosen row and cell function are arbitrary.
theorem readFill (x : Grid Row Col) (r : Row) (b : Prop) (thin : ∀ s, ∃ c, ¬x s c) :
    decode (fill x r b) ↔ b := by
  constructor
  · rintro ⟨s,hs⟩
    obtain ⟨c,hc⟩ := thin s
    exact ((hs c).resolve_left hc).2
  · exact fun hb => ⟨r,fun _ => .inr ⟨rfl,hb⟩⟩

theorem readOmit (c : Grid Row Col) (f : Row → Col) (b : Prop)
    (thin : ∃ r, ∀ a, ¬c r a) :
    decode (omitCell c f b) ↔ b := by
  constructor
  · rintro ⟨r,h⟩
    exact (h (f r)).2.resolve_left (fun w => w rfl)
  · obtain ⟨r,hr⟩ := thin
    exact fun hb => ⟨r,fun a => ⟨hr a,.inr hb⟩⟩

end Square

section Order
variable {V : Type}
abbrev Word (V : Type) := V → Prop

-- A and B give the desired decoded value at each position of its
-- square. Outside squares the row and cell predicates are empty.
def low (X row A : Word V) : Word V := fun v => X v ∨ (row v ∧ A v)
def high (C cell B : Word V) : Word V := fun v => ¬C v ∧ (¬cell v ∨ B v)
def overlap (p q : Word V) := ∃ v, p v ∧ q v
def inc (T : Word V → Prop) := ∀ x y, (∀ v, x v → y v) → T x → T y

theorem collisions (T : Word V → Prop) (pos : inc T)
    (X row A C cell B : Word V) (order : ∀ v, A v → B v)
    (mark : T (low X row A)) (opposite : ¬T (high C cell B)) :
    (overlap X (fun v => ¬high C cell B v) ∨ overlap C row) ∧
    (overlap C (low X row A) ∨ overlap X cell) := by
  have ex : ∃ v, low X row A v ∧ ¬high C cell B v := by
    apply Classical.byContradiction
    intro no
    apply opposite
    refine pos _ _ ?_ mark
    intro v hv
    exact Classical.byContradiction (fun hn => no ⟨v,hv,hn⟩)
  obtain ⟨v,hv,hc⟩ := ex
  constructor
  · rcases hv with x | ⟨r,a⟩
    · exact .inl ⟨v,x,hc⟩
    · exact .inr ⟨v,Classical.byContradiction (fun n => hc ⟨n,.inr (order v a)⟩),r⟩
  · by_cases c : C v
    · exact .inl ⟨v,c,hv⟩
    right
    rcases hv with x | ⟨_,a⟩
    · exact ⟨v,x,Classical.byContradiction (fun n => hc ⟨c,.inl n⟩)⟩
    · exact (hc ⟨c,.inr (order v a)⟩).elim
end Order

#print axioms monotone
#print axioms readFill
#print axioms readOmit
#print axioms collisions

section Count
variable {Ω V : Type}

noncomputable def count (xs : List Ω) (p : Ω → Prop) :=
  (xs.map (fun x => (if p x then 1 else 0 : Nat))).sum

theorem unionCount (xs : List Ω) (p q r : Ω → Prop)
    (incl : ∀ x, p x → q x ∨ r x) :
    count xs p ≤ count xs q + count xs r := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    have h : (if p x then 1 else 0 : Nat) ≤
        (if q x then 1 else 0) + (if r x then 1 else 0) := by
      by_cases hp : p x
      · rcases incl x hp with hq | hr
        · simp [hp,hq]
        · simp [hp,hr]
      · simp [hp]
    unfold count at *
    simp only [List.map_cons,List.sum_cons]
    omega

-- xs enumerates fresh requests. ks indexes chosen witnesses.
-- included k means that k is in the fresh label. bad k is the
-- first or second collision event for the fixed witness at k.
theorem withWitnesses (xs : List Ω) (ks : List V) (mark : Ω → Prop)
    (included bad : V → Ω → Prop)
    (hit : ∀ k ∈ ks, ∀ x, mark x → included k x → bad k x)
    (limit : Nat)
    (errors : ∀ k ∈ ks, count xs (fun x => included k x ∧ bad k x) ≤ limit) :
    count xs mark ≤ count xs (fun x => ∀ k ∈ ks, ¬included k x) + ks.length * limit := by
  let fail := fun k x => included k x ∧ bad k x
  have decomp : ∀ x, mark x → (∀ k ∈ ks, ¬included k x) ∨ ∃ k ∈ ks, fail k x := by
    intro x hx
    by_cases avoid : ∀ k ∈ ks, ¬included k x
    · exact .inl avoid
    right
    apply Classical.byContradiction
    intro no
    exact avoid (fun k hk hi => no ⟨k,hk,hi,hit k hk x hx hi⟩)
  have bound (ls : List V) (ok : ∀ k ∈ ls, count xs (fail k) ≤ limit) :
      count xs (fun x => ∃ k ∈ ls, fail k x) ≤ ls.length * limit := by
    induction ls with
    | nil =>
      simp [count]
      clear errors
      induction xs with
      | nil => rfl
      | cons _ _ ih => simpa using ih
    | cons k ls ih =>
      have step := ih (fun a ha => ok a (List.mem_cons_of_mem k ha))
      rw [List.length_cons,Nat.succ_mul,Nat.add_comm]
      refine Nat.le_trans (unionCount xs _ (fail k)
        (fun x => ∃ a ∈ ls, fail a x) ?_) (Nat.add_le_add (ok k (by simp)) step)
      rintro x ⟨a,ha,hx⟩
      rcases List.mem_cons.mp ha with rfl | hm
      · exact .inl hx
      · exact .inr ⟨a,hm,hx⟩
  exact Nat.le_trans (unionCount xs _ _ _ decomp) (Nat.add_le_add_left (bound ks errors) _)

#print axioms withWitnesses
end Count
end CountedOrder
