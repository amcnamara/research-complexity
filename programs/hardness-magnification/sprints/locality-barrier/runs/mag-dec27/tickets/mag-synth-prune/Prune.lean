import Chain

/-!
The tail includes the input masks as possible pin sites. Its input is
the formal vector produced by the two guards. Any subset of tail sites
may have been pinned. The proof only uses correctness on the actual image.
-/

namespace PinChain

abbrev Input (n : Nat) := {x : List Bool // x.length = n}
abbrev Interface (n : Nat) := Input n → Bool → Bool → Input n
abbrev Test (n : Nat) := Input n → Bool

variable {n : Nat} {I : Type}

def normal (m : Interface n) (x : Input n) :=
  m x (guard x.val) (guard x.val)

def Correct (f : Test n) (m : Interface n) (tail : Test n) :=
  ∀ x, tail (normal m x) = f x

/-- Input-side assumptions. The mixed cases only matter at weight at most 2. -/
structure Conditions (f : Test n) (m : Interface n) : Prop where
  pass : ∀ x, m x false false = x
  low : ∀ x : Input n, ones x.val ≤ 2 → f x = true
  mix : ∀ (x : Input n) a b, ones x.val ≤ 2 → a ≠ b → f (m x a b) = false

theorem image {f : Test n} {m : Interface n} {tail : Test n}
    (h : Conditions f m) (ok : Correct f m tail)
    (y : Input n) (no : f y = false) : tail y = false := by
  have high : ¬ guard y.val = true := by
    intro small
    have yes := h.low y (Nat.le_trans ((weight y.val).mp small) (by decide))
    simp [yes] at no
  have e : guard y.val = false := Bool.eq_false_iff.mpr high
  simpa [normal, e, h.pass, no] using ok y

def faulty (m : Interface n) (left : Bool) (s : Site) (v : Bool) (x : Input n) :=
  let a := s.pin v x.val
  let b := guard x.val
  if left then m x a b else m x b a

/-- Detect a fault of either polarity in either physical copy, even after
an arbitrary change to the tail that preserves normal answers. -/
theorem guardNecessary {f : Test n} {m : Interface n} {tail : Test n}
    (h : Conditions f m) (ok : Correct f m tail)
    (left : Bool) (s : Site) (len : s.size = n) (v : Bool) :
    ∃ x : Input n, ones x.val ≤ 2 ∧ tail (faulty m left s v x) ≠ f x := by
  obtain ⟨x, size, small, flip⟩ := detects s v
  let y : Input n := ⟨x, size.trans len⟩
  refine ⟨y, small, ?_⟩
  have no : f (faulty m left s v y) = false := by
    cases left
    · exact h.mix y _ _ small (Ne.symm flip)
    · exact h.mix y _ _ small flip
  rw [image h ok _ no, h.low y small]
  decide

abbrev Pins (I : Type) := I → Option Bool

def setPin [DecidableEq I] (p : Pins I) (i : I) (v : Bool) : Pins I :=
  fun j => if j = i then some v else p j

def Minimal [DecidableEq I] (good : Pins I → Prop) (p : Pins I) :=
  good p ∧ ∀ i, p i = none → ∀ v, ¬good (setPin p i v)

/-- Termination by the length of any covering list of unpaid choices.
Labels need not be in topological order or even distinct. -/
private theorem shrink [DecidableEq I] (good : Pins I → Prop)
    (k : Nat) (rest : List I) (bound : rest.length ≤ k) (p : Pins I)
    (live : good p) (cover : ∀ i, p i = none → i ∈ rest) :
    ∃ q, Minimal good q := by
  classical
  induction k generalizing rest p with
  | zero =>
    refine ⟨p, live, ?_⟩
    intro i free
    have := List.length_pos_of_mem (cover i free)
    omega
  | succ k ih =>
    by_cases more : ∃ i, p i = none ∧ ∃ v, good (setPin p i v)
    · obtain ⟨i, free, v, step⟩ := more
      have inside := cover i free
      refine ih (rest.erase i) ?_ (setPin p i v) step ?_
      · rw [List.length_erase_of_mem inside]
        omega
      intro j openSlot
      by_cases e : j = i
      · simp [setPin, e] at openSlot
      exact (List.mem_erase_of_ne e).mpr (cover j (by simpa [setPin, e] using openSlot))
    refine ⟨p, live, ?_⟩
    intro i free v next
    exact more ⟨i, free, v, next⟩

/-- Simultaneous existence of a final tail state with no harmless
remaining pins, and of detecting inputs for all surviving sites. -/
theorem irredundant [DecidableEq I] (ids : List I) (cover : ∀ i, i ∈ ids)
    (f : Test n) (m : Interface n) (tail : Pins I → Test n)
    (h : Conditions f m) (base : Correct f m (tail (fun _ => none))) :
    ∃ p, Correct f m (tail p) ∧
      (∀ i, p i = none → ∀ v, ∃ x, tail (setPin p i v) (normal m x) ≠ f x) ∧
      (∀ left s, s.size = n → ∀ v, ∃ x : Input n,
          ones x.val ≤ 2 ∧ tail p (faulty m left s v x) ≠ f x) := by
  classical
  obtain ⟨p, ok, stop⟩ := shrink (fun q => Correct f m (tail q))
    ids.length ids (Nat.le_refl _) (fun _ => none) base (fun i _ => cover i)
  refine ⟨p, ok, ?_, fun left s size v => guardNecessary h ok left s size v⟩
  intro i free v
  exact Classical.byContradiction fun missing =>
    stop i free v fun x => Classical.byContradiction fun ne => missing ⟨x, ne⟩

#print axioms guardNecessary
#print axioms irredundant

end PinChain
