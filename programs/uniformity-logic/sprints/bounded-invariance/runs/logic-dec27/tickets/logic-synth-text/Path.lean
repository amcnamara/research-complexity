import Std

/- Directed path rigidity from the semantic block conditions.
   Number the starts in auxiliary order by 0,...,n-1. No assumption
   that the graph is connected, acyclic or even loop-free. -/
namespace BlockPath

variable {V : Type} {E : V → V → Prop} {n k : Nat}

def Walk (E : V → V → Prop) : Nat → V → V → Prop
  | 0 => fun x y => x = y
  | j+1 => fun x y => ∃ z, Walk E j x z ∧ E z y

def Functional (E : V → V → Prop) := ∀ {u x y}, E u x → E u y → x = y

theorem truncate {x y : V} {i j : Nat} (h : Walk E j x y) (hi : i ≤ j) :
    ∃ z, Walk E i x z := by
  induction j generalizing y with
  | zero =>
    have : i = 0 := by omega
    exact this.symm ▸ (show ∃ z, Walk E 0 x z from ⟨y, h⟩)
  | succ j ih =>
    by_cases ht : i = j+1
    · exact ⟨y, ht.symm ▸ h⟩
    obtain ⟨z, xz, _⟩ := h
    exact ih xz (by omega)

theorem forward (hf : Functional E) {j : Nat} {u x y : V}
    (hx : Walk E j u x) (hy : Walk E j u y) : x = y := by
  induction j generalizing x y with
  | zero => exact Eq.trans (Eq.symm hx) hy
  | succ j ih =>
    obtain ⟨v, hv, vx⟩ := hx
    obtain ⟨w, hw, wy⟩ := hy
    have he := ih hv hw
    subst w
    exact hf vx wy

theorem cancel (hb : Functional (fun x y => E y x)) {j : Nat} {u v x : V}
    (hu : Walk E j u x) (hv : Walk E j v x) : u = v := by
  induction j generalizing x with
  | zero => exact Eq.trans hu (Eq.symm hv)
  | succ j ih =>
    obtain ⟨a, ha, ax⟩ := hu
    obtain ⟨b, hb', bx⟩ := hv
    have he : a = b := hb ax bx
    subst b
    exact ih ha hb'

abbrev Slot (n k : Nat) := Fin n × Fin k

-- The graph between coordinates is the row-major successor on n blocks of k positions.
def next (s t : Slot n k) :=
  (s.1 = t.1 ∧ s.2.val+1 = t.2.val) ∨
  (s.1.val+1 = t.1.val ∧ s.2.val+1 = k ∧ t.2.val = 0)

structure Format (E : V → V → Prop) (a : Fin n → V) (k : Nat) : Prop where
  positive : 0 < k
  nonempty : 0 < n
  distinct : ∀ i j, a i = a j → i = j
  out : Functional E
  back : Functional (fun x y => E y x)
  full : ∀ i, ∃ x, Walk E (k-1) (a i) x
  cover : ∀ x, ∃ s : Slot n k, Walk E s.2.val (a s.1) x
  disjoint : ∀ (s t : Slot n k) x,
      Walk E s.2.val (a s.1) x → Walk E t.2.val (a t.1) x → s.2 = t.2
  joins : ∀ i j, Walk E k (a i) (a j) ↔ i.val + 1 = j.val

variable {a : Fin n → V}

def atSlot (E : V → V → Prop) (a : Fin n → V) (s : Slot n k) (x : V) :=
  Walk E s.2.val (a s.1) x

theorem occupied (h : Format E a k) (s : Slot n k) : ∃ x, atSlot E a s x := by
  obtain ⟨y, hy⟩ := h.full s.1
  exact truncate hy (by have := s.2.isLt; omega)

theorem no_overlap (h : Format E a k) (s t : Slot n k) (x : V)
    (hs : atSlot E a s x) (ht : atSlot E a t x) : s = t := by
  have he := h.disjoint s t x hs ht
  unfold atSlot at hs ht
  rw [he] at hs
  exact Prod.ext (h.distinct _ _ (cancel (E := E) h.back hs ht)) he

theorem extend {u x y : V} {i : Nat} (hf : Functional E)
    (hx : Walk E i u x) (hy : Walk E (i+1) u y) : E x y := by
  obtain ⟨z, hz, zy⟩ := hy
  exact (forward (E := E) hf hz hx) ▸ zy

theorem forced (h : Format E a k) (s t : Slot n k) (x y : V)
    (hx : atSlot E a s x) (hy : atSlot E a t y) : E x y ↔ next s t := by
  unfold atSlot at hx hy
  have si := s.2.isLt
  have ti := t.2.isLt
  constructor
  · intro edge
    by_cases mid : s.2.val+1 < k
    · let m : Slot n k := (s.1, ⟨s.2.val+1, mid⟩)
      have same : m = t := no_overlap h m t y ⟨x, hx, edge⟩ hy
      subst t
      exact Or.inl ⟨rfl, rfl⟩
    · have last : s.2.val + 1 = k := by omega
      have start : t.2.val = 0 := by
        cases ht : t.2.val with
        | zero => rfl
        | succ j =>
          rw [ht] at hy
          obtain ⟨z, hz, zy⟩ := hy
          have ex : z = x := h.back zy edge
          subst z
          let m : Slot n k := (t.1, ⟨j, by omega⟩)
          have eq := h.disjoint s m x hx hz
          have : s.2.val = j := congrArg Fin.val eq
          omega
      rw [start] at hy
      have ha : a t.1 = y := hy
      right
      refine ⟨(h.joins _ _).mp ?_, last, start⟩
      rw [ha]
      have walk : Walk E (s.2.val+1) (a s.1) y := ⟨x, hx, edge⟩
      rw [last] at walk
      exact walk
  · rintro (⟨eq, step⟩ | ⟨step, last, start⟩)
    · rw [← eq, ← step] at hy
      exact extend (E := E) h.out hx hy
    · rw [start] at hy
      have ha : a t.1 = y := hy
      have join := (h.joins _ _).mpr step
      rw [ha] at join
      apply extend (E := E) h.out hx
      rw [last]
      exact join

-- Existence in both directions, uniqueness in both directions, and
-- reflection as well as preservation of every edge.
theorem path (h : Format E a k) :
    (∀ s : Slot n k, ∃ x, atSlot E a s x) ∧
    (∀ x, ∃ s : Slot n k, atSlot E a s x) ∧
    (∀ (s : Slot n k) x y, atSlot E a s x → atSlot E a s y → x = y) ∧
    (∀ (s t : Slot n k) x, atSlot E a s x → atSlot E a t x → s = t) ∧
    (∀ (s t : Slot n k) x y, atSlot E a s x → atSlot E a t y → (E x y ↔ next s t)) :=
  ⟨occupied h, h.cover, fun _ _ _ => forward (E := E) h.out, no_overlap h, forced h⟩

#print axioms path
end BlockPath
