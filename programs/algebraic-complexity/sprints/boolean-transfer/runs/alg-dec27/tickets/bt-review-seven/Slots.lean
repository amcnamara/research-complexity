import Std

/- The ordered slot construction, indexed from zero. The size parameter n
   counts forks, so the interval has n+1 leaves. A fork stores the number
   of forks on the left. Slots outside the allocation may have size zero.
   Gate identifiers are natural numbers. Valid gate choices and their path
   weights are separate from the address and multiplicity assertions here. -/

namespace Reconstruction

inductive Slot
  | leaf (p : Nat)
  | fork (j : Nat)

structure Move where
  first : Nat
  size : Nat
  source : Nat
  endpoint : Nat
  cut : Nat
  left : Nat
  right : Nat

abbrev Tape := Slot → Move

inductive Tree
  | tip (m : Move)
  | join (m : Move) (l r : Tree)

def root (p j n : Nat) : Slot :=
  match n with
  | 0 => .leaf p
  | _ + 1 => .fork j

def Fits (m : Move) (p n s : Nat) : Prop :=
  m.first = p ∧ m.size = n ∧ m.source = s

def Accept (t : Tape) (p j n s : Nat) : Prop := Fits (t (root p j n)) p n s

/-- After matching the send and receive markers, each selected fork
    has a legal split and both child slots accept its two demands. -/
def Matched (t : Tape) : Prop :=
  ∀ p j n s, Accept t p j (n+1) s →
    let m := t (.fork j)
    m.cut ≤ n ∧ Accept t p (j+1) m.cut m.left ∧
      Accept t (p+m.cut+1) (j+m.cut+1) (n-m.cut) m.right

inductive Reads (t : Tape) : Nat → Nat → Nat → Nat → Tree → Prop
  | tip {p j s m} (here : t (.leaf p) = m) (ok : Fits m p 0 s) :
      Reads t p j 0 s (.tip m)
  | join {p j n s m l r} (here : t (.fork j) = m) (ok : Fits m p (n+1) s)
      (cut : m.cut ≤ n)
      (left : Reads t p (j+1) m.cut m.left l)
      (right : Reads t (p+m.cut+1) (j+m.cut+1) (n-m.cut) m.right r) :
      Reads t p j (n+1) s (.join m l r)

variable {t u : Tape} {p j n s : Nat} {a b : Tree}

theorem reconstruct (good : Matched t) (ok : Accept t p j n s) :
    ∃ a, Reads t p j n s a := by
  induction n using Nat.strongRecOn generalizing p j s with
  | ind n ih =>
    cases n with
    | zero => exact ⟨_, .tip rfl ok⟩
    | succ n =>
      obtain ⟨cut, hl, hr⟩ := good p j n s ok
      obtain ⟨l, left⟩ := ih _ (Nat.lt_succ_of_le cut) hl
      obtain ⟨r, right⟩ := ih _ (Nat.lt_succ_of_le (Nat.sub_le _ _)) hr
      exact ⟨_, .join rfl ok cut left right⟩

theorem deterministic (x : Reads t p j n s a) (y : Reads t p j n s b) : a = b := by
  induction x generalizing b with
  | tip here ok =>
    cases y with
    | tip there _ => exact congrArg Tree.tip (here.symm.trans there)
  | join here ok cut left right il ir =>
    cases y with
    | join there _ _ l r =>
      cases here.symm.trans there
      rw [il l, ir r]

def Block (p j n : Nat) : Slot → Prop
  | .leaf i => p ≤ i ∧ i ≤ p+n
  | .fork i => j ≤ i ∧ i < j+n

/-- Two encodings of the same ordered expansion agree on the entire
    interval, including all slots below the two immediate children. -/
theorem allSlots (x : Reads t p j n s a) (y : Reads u p j n s a) :
    ∀ v, Block p j n v → t v = u v := by
  induction x with
  | @tip p j s m here ok =>
    cases y with
    | tip there _ =>
      rintro (i|i) h <;> simp only [Block] at h
      · have eq : i = p := by omega
        subst i
        exact here.trans there.symm
      · omega
  | @join p j n s m l r here ok cut left right il ir =>
    cases y with
    | join there _ _ l' r' =>
      specialize il l'
      specialize ir r'
      rintro (i|i) h <;> simp only [Block] at h
      · by_cases hi : i ≤ p + m.cut
        · exact il (.leaf i) (by unfold Block; omega)
        · exact ir (.leaf i) (by unfold Block; omega)
      · by_cases hi : i = j
        · subst i
          exact here.trans there.symm
        by_cases hk : i ≤ j + m.cut
        · exact il (.fork i) (by unfold Block; omega)
        · exact ir (.fork i) (by unfold Block; omega)

/-- A labeled ordered expansion, with no assigned fork addresses. -/
inductive Legal : Nat → Nat → Nat → Tree → Prop
  | tip {p s m} (ok : Fits m p 0 s) : Legal p 0 s (.tip m)
  | join {p n s m l r} (ok : Fits m p (n+1) s) (cut : m.cut ≤ n)
      (left : Legal p m.cut m.left l)
      (right : Legal (p+m.cut+1) (n-m.cut) m.right r) :
      Legal p (n+1) s (.join m l r)

theorem localRead (x : Reads t p j n s a)
    (same : ∀ v, Block p j n v → t v = u v) : Reads u p j n s a := by
  induction x with
  | @tip p j s m here ok =>
    exact .tip ((same (.leaf p) (by simp [Block])).symm.trans here) ok
  | @join p j n s m l r here ok cut left right il ir =>
    refine .join ((same (.fork j) (by simp [Block])).symm.trans here) ok cut
      (il ?_) (ir ?_)
    all_goals
      intro v h
      apply same
      cases v <;> simp only [Block] at * <;> omega

/-- The two child intervals can always be filled simultaneously. -/
theorem place (x : Legal p n s a) (j : Nat) : ∃ t, Reads t p j n s a := by
  classical
  induction x generalizing j with
  | @tip p s m ok => exact ⟨fun _ => m, .tip rfl ok⟩
  | @join p n s m l r ok cut left right il ir =>
    obtain ⟨tl, hl⟩ := il (j+1)
    obtain ⟨tr, hr⟩ := ir (j+m.cut+1)
    let v : Tape := fun i =>
      if i = .fork j then m else if Block p (j+1) m.cut i then tl i else tr i
    refine ⟨v, .join (by simp [v]) ok cut (localRead hl ?_) (localRead hr ?_)⟩
    · intro i h
      have neq : i ≠ .fork j := by
        intro he
        subst i
        simp only [Block] at h
        omega
      simp [v, neq, h]
    · intro i h
      have neq : i ≠ .fork j := by
        intro he
        subst i
        simp only [Block] at h
        omega
      have sep : ¬ Block p (j+1) m.cut i := by
        cases i <;> simp only [Block] at * <;> omega
      simp [v, neq, sep]

theorem legalOfRead (x : Reads t p j n s a) : Legal p n s a := by
  induction x with
  | tip _ ok => exact .tip ok
  | join _ ok cut _ _ il ir => exact .join ok cut il ir

theorem accepts (x : Reads t p j n s a) : Accept t p j n s := by
  cases x with
  | tip h ok => simpa only [Accept, root, h] using ok
  | join h ok _ _ _ => simpa only [Accept, root, h] using ok

/-- Every fork in an occupied block sends calls to accepting slots. -/
theorem calls (x : Reads t p j n s a) :
    ∀ i, j ≤ i → i < j+n →
      let m := t (.fork i)
      m.cut < m.size ∧ Accept t m.first (i+1) m.cut m.left ∧
      Accept t (m.first+m.cut+1) (i+m.cut+1) (m.size-1-m.cut) m.right := by
  induction x with
  | tip _ _ =>
    intro i lo hi
    omega
  | @join p j n s m l r here ok cut left right il ir =>
    intro i lo hi
    by_cases atRoot : i = j
    · subst i
      rw [here]
      obtain ⟨f, sz, _⟩ := ok
      simp only [f, sz, Nat.add_sub_cancel]
      exact ⟨Nat.lt_succ_of_le cut, accepts left, accepts right⟩
    by_cases inLeft : i ≤ j + m.cut
    · exact il i (by omega) (by omega)
    · exact ir i (by omega) (by omega)

#print axioms legalOfRead
#print axioms accepts
#print axioms calls
#print axioms localRead
#print axioms place
#print axioms reconstruct
#print axioms deterministic
#print axioms allSlots

end Reconstruction
