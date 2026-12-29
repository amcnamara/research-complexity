import Mathlib.Data.Finset.Card

/-! The adaptive whole-reply adversary of access.md.

Layer j has width 2^(j+1) per group. Use group false before the last layer L.
Unused positions and unused groups in a mask may have arbitrary values.
The stronger reply gives all parent tests plus the selected pair test and
a group-zero pair test. The latter can fill any remaining pair gates.
-/
namespace EndpointMasks

abbrev Row := Nat → Bool → Nat → Nat
abbrev Mask := Nat → Bool → Nat → Bool
abbrev Cells := Nat → Bool → Finset Nat
abbrev Answer := Mask × Bool × Bool

-- Row j specifies parents in layer j of positions in layer j+1.
def value (p : Row) : Nat → Bool → Nat → Bool
  | 0, _, i => decide (i = 1)
  | j+1, b, i => value p j false (p j b i)

theorem sameValue (p p' : Row) (t : Nat)
    (eq : ∀ j < t, p j = p' j) : value p t = value p' t := by
  induction t with
  | zero => rfl
  | succ j ih =>
    funext b i
    rw [value, value, eq j (by omega), ih (fun k h => eq k (by omega))]

structure Instance where
  parents : Row
  left : Bool → Nat
  right : Bool → Nat
  bit : Bool

def bounded (p : Row) := ∀ j b i, p j b i < 2^(j+1)

def legal (L : Nat) (x : Instance) : Prop :=
  bounded x.parents ∧ ∀ b,
    x.left b < 2^(L+1) ∧ x.right b < 2^(L+1) ∧ x.left b ≠ x.right b ∧
    (value x.parents L b (x.left b) ^^ value x.parents L b (x.right b)) = b

def pair (L : Nat) (q : Mask) (x : Instance) (b : Bool) :=
  q L b (x.left b) ^^ q L b (x.right b)

def reply (L : Nat) (q : Mask) (x : Instance) : Answer :=
  (fun j b i => q j false (x.parents j b i), pair L q x x.bit, pair L q x false)

-- F contains exactly the constraints already imposed on the transcript.
def survives (L : Nat) : Nat → (Instance → Prop) → Prop
  | 0, F => ∀ b, ∃ x, F x ∧ legal L x ∧ x.bit = b
  | k+1, F => ∀ q, ∃ a, survives L k (fun x => F x ∧ reply L q x = a)

def Wide (t : Nat) (C : Cells) : Prop :=
  ∀ j, t ≤ j → ∀ b, 2^(j-t+1) ≤ (C j b).card ∧ ∀ i ∈ C j b, i < 2^(j+1)

def target (L t : Nat) (b : Bool) := if t = L then b else true

-- At the exposed layer we can already realize the two values needed next.
def ready (L t : Nat) (p : Row) (C : Cells) : Prop :=
  ∀ b, ∃ u ∈ C t b, ∃ v ∈ C t b, u ≠ v ∧
    value p t b u = false ∧ value p t b v = target L t b

def agrees (L t : Nat) (p : Row) (C : Cells) (x : Instance) : Prop :=
  (∀ j < t, x.parents j = p j) ∧
  (∀ j, t ≤ j → ∀ b i, x.parents j b i ∈ C j false) ∧
  (∀ b, x.left b ∈ C L b ∧ x.right b ∈ C L b)

theorem half (s : Finset Nat) (f : Nat → Bool) :
    ∃ b, s.card ≤ 2 * (s.filter (fun i => f i = b)).card := by
  have eq : s = s.filter (fun i => f i = false) ∪ s.filter (fun i => f i = true) := by
    ext i
    cases h : f i <;> simp [h]
  have le := Finset.card_union_le (s.filter (fun i => f i = false))
      (s.filter (fun i => f i = true))
  rw [← eq] at le
  by_cases h : s.card ≤ 2 * (s.filter (fun i => f i = false)).card
  · exact ⟨false, h⟩
  · exact ⟨true, by omega⟩

theorem shrink (t : Nat) (C : Cells) (hc : Wide t C) (q : Mask) :
    ∃ (D : Cells) (f : Nat → Bool → Bool), Wide (t+1) D ∧
      ∀ j b i, i ∈ D j b → i ∈ C j b ∧ q j b i = f j b := by
  have chooseBit : ∀ j b, ∃ a, (C j b).card ≤
      2 * ((C j b).filter (fun i => q j b i = a)).card :=
    fun j b => half (C j b) (q j b)
  choose f hf using chooseBit
  refine ⟨fun j b => (C j b).filter (fun i => q j b i = f j b), f, ?_,
    fun _ _ _ hi => Finset.mem_filter.mp hi⟩
  intro j hj b
  obtain ⟨size, bound⟩ := hc j (by omega) b
  refine ⟨?_, fun i hi => bound i (Finset.mem_filter.mp hi).1⟩
  change 2^(j-(t+1)+1) ≤ ((C j b).filter (fun i => q j b i = f j b)).card
  have h := hf j b
  rw [show j-t+1 = (j-(t+1)+1)+1 by omega, Nat.pow_succ] at size
  omega

theorem advance (L t : Nat) (lt : t < L) (p : Row) (bp : bounded p)
    (C D : Cells) (wc : Wide t C) (rc : ready L t p C) (wd : Wide (t+1) D) :
    ∃ p' : Row, bounded p' ∧ ready L (t+1) p' D ∧
      (∀ j < t, p' j = p j) ∧ (∀ b i, p' t b i ∈ C t false) := by
  obtain ⟨u, hu, v, hv, _, vu, vv⟩ := rc false
  simp [target, Nat.ne_of_lt lt] at vv
  have distinct : ∀ b, ∃ s ∈ D (t+1) b, ∃ e ∈ D (t+1) b, s ≠ e := by
    intro b
    apply Finset.one_lt_card.mp
    simpa using (wd (t+1) (by omega) b).1
  choose s hs e he ne using distinct
  let next : Bool → Nat → Nat := fun b i =>
    if i = e b ∧ target L (t+1) b = true then v else u
  let p' : Row := fun j => if j = t then next else p j
  have before : ∀ j < t, p' j = p j := fun j h => if_neg (Nat.ne_of_lt h)
  have hval := sameValue p' p t before
  have mem : ∀ b i, p' t b i ∈ C t false := by
    intro b i
    simp only [p', if_pos rfl, next]
    split <;> assumption
  refine ⟨p', ?_, ?_, before, mem⟩
  · intro j b i
    by_cases h : j = t
    · subst j
      exact (wc t (by omega) false).2 _ (mem b i)
    · simp only [p', if_neg h]
      exact bp j b i
  · intro b
    refine ⟨s b, hs b, e b, he b, ne b, ?_, ?_⟩
    · rw [value, hval]
      simp [p', next, ne b, vu]
    · rw [value, hval]
      cases h : target L (t+1) b <;> simp [p', next, h, vv, vu]

theorem adaptive (L k t : Nat) (total : t + k = L) (p : Row)
    (C : Cells) (bp : bounded p) (wc : Wide t C) (rc : ready L t p C)
    (F : Instance → Prop) (compatible : ∀ x, agrees L t p C x → F x) :
    survives L k F := by
  induction k generalizing t p C F with
  | zero =>
    have ht : t = L := by omega
    subst t
    choose s hs e he ne vs ve using rc
    have nonempty : ∀ j, ∃ i, L ≤ j → i ∈ C j false := by
      intro j
      by_cases hj : L ≤ j
      · have pos := (wc j hj false).1
        obtain ⟨i, hi⟩ := Finset.card_pos.mp (Nat.lt_of_lt_of_le (Nat.two_pow_pos _) pos)
        exact ⟨i, fun _ => hi⟩
      · exact ⟨0, fun h => False.elim (hj h)⟩
    choose f hf using nonempty
    let p' : Row := fun j => if j < L then p j else fun _ _ => f j
    have past : ∀ j < L, p' j = p j := fun j hj => if_pos hj
    have val := sameValue p' p L past
    intro bit
    let x : Instance := ⟨p', s, e, bit⟩
    refine ⟨x, compatible x ⟨past, ?_, fun b => ⟨hs b, he b⟩⟩, ⟨?_, ?_⟩, rfl⟩
    · intro j hj b i
      simp only [x, p', if_neg (Nat.not_lt.mpr hj)]
      exact hf j hj
    · intro j b i
      change p' j b i < _
      by_cases hj : j < L
      · rw [past j hj]
        exact bp j b i
      · simp only [p', if_neg hj]
        exact (wc j (by omega) false).2 _ (hf j (by omega))
    · intro b
      have h := (wc L (by omega) b).2
      refine ⟨h _ (hs b), h _ (he b), ne b, ?_⟩
      change (value p' L b (s b) ^^ value p' L b (e b)) = b
      rw [val, vs, ve]
      simp [target]
  | succ k ih =>
    intro q
    have lt : t < L := by omega
    obtain ⟨D, f, wd, mono⟩ := shrink t C wc q
    obtain ⟨p', bp', rd, past, fresh⟩ := advance L t lt p bp C D wc rc wd
    let tests : Mask := fun j b i =>
      if j < t+1 then q j false (p' j b i) else f j false
    refine ⟨(tests, false, false), ih (t+1) (by omega) p' D bp' wd rd _ ?_⟩
    intro x hx
    obtain ⟨fixed, later, last⟩ := hx
    constructor
    · apply compatible
      refine ⟨fun j hj => (fixed j (by omega)).trans (past j hj), ?_, ?_⟩
      · intro j hj b i
        by_cases jt : j = t
        · subst j
          rw [fixed t (by omega)]
          exact fresh b i
        · exact (mono j false _ (later j (by omega) b i)).1
      · intro b
        exact ⟨(mono L b _ (last b).1).1, (mono L b _ (last b).2).1⟩
    · have zero : ∀ b, pair L q x b = false := by
        intro b
        rw [pair, (mono L b _ (last b).1).2, (mono L b _ (last b).2).2,
          Bool.xor_self]
      unfold reply
      rw [zero, zero]
      congr 1
      funext j b i
      by_cases hj : j < t+1
      · rw [fixed j hj]
        simp only [tests, if_pos hj]
      · simp only [tests, if_neg hj]
        exact (mono j false _ (later j (by omega) b i)).2

theorem wholeLower (L : Nat) (pos : 0 < L) :
    survives L L (fun _ => True) := by
  let C : Cells := fun j _ => Finset.range (2^(j+1))
  let p : Row := fun _ _ _ => 0
  refine adaptive L L 0 (by omega) p C ?_ ?_ ?_ _ (fun _ _ => trivial)
  · intro j b i
    exact Nat.two_pow_pos _
  · intro j hj b
    simp [C]
  · intro b
    refine ⟨0, by simp [C], 1, by simp [C], by decide, rfl, ?_⟩
    simp [value, target, Nat.ne_of_lt pos]

#print axioms wholeLower

end EndpointMasks
