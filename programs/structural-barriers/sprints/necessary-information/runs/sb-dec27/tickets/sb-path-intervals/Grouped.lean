import Scan

/-!
A grouped version of the pinned binary scan. Only the layout, time
and state determine a gate. Layout boundaries are numbers of address
positions already consumed. A pending bit is the low bit of the
extended prefix in scan.py.
-/

namespace Grouped
open AdaptiveScan (Wire equal pos half)

structure Layout where
  n : Nat
  k : Nat
  cut : Nat → Nat
  first : cut 0 = 0
  last : cut k = n
  positive : 0 < k
  grows : ∀ g, g < k → cut g < cut (g+1)
  inside : ∀ g, g < k → cut (g+1) ≤ n
  radix : ∀ g, g < k → 2^(cut (g+1) - cut g) ≤ 2*n

inductive Label where
  | pair (g d j : Nat) (e : Bool) (pending : Option Bool)
  | wait (g j : Nat) (e : Bool)
  | saved (v : Bool)

open Label

namespace Layout
variable (L : Layout)

def bits (g : Nat) := L.cut (g+1) - L.cut g
def size (g : Nat) := 2^(L.n - L.cut g)

theorem span {g : Nat} (h : g < L.k) : L.cut g + L.bits g = L.cut (g+1) := by
  have := L.grows g h
  unfold bits
  omega

theorem factor {g : Nat} (h : g < L.k) : L.size g = 2^L.bits g * L.size (g+1) := by
  have := L.span h
  have := L.inside g h
  unfold size
  rw [show L.n - L.cut g = L.bits g + (L.n - L.cut (g+1)) by omega,Nat.pow_add]

def gate (t : Nat) : Label → Wire × (Bool → Label)
  | pair g d j e none =>
    (.i (L.cut g+d), fun v => pair g d j e (some v))
  | pair g d j e (some b) =>
    (.x (L.cut g+d), fun v =>
      let f := e && (v == b)
      let r := 2*j + b.toNat
      if d+1 = L.bits g then wait g r f else pair g (d+1) r f none)
  | wait g j e =>
    let z := t-2*L.cut (g+1)
    if z % L.size g = j*L.size (g+1) then
      if g+1 = L.k then (.v z, fun v => saved (e && v))
      else (.i (L.cut (g+1)), fun v => pair (g+1) 0 0 e (some v))
    else (.v z, fun _ => wait g j e)
  | saved v => (.v (t-2*L.n), fun _ => saved v)

def legal : Label → Prop
  | pair g d j _ _ => g < L.k ∧ d < L.bits g ∧ j < 2^d
  | wait g j _ => g < L.k ∧ j < 2^L.bits g
  | saved _ => True

theorem initial : L.legal (pair 0 0 0 true none) := by
  have := L.grows 0 L.positive
  exact ⟨L.positive,by unfold bits; omega,by decide⟩

theorem legal_step (t : Nat) (s : Label) (v : Bool) (h : L.legal s) :
    L.legal ((L.gate t s).2 v) := by
  cases s with
  | saved v => trivial
  | pair g d j e option =>
    cases option with
    | none => exact h
    | some b =>
      obtain ⟨gk,dc,jd⟩ := h
      have next : 2*j+b.toNat < 2^(d+1) := by
        rw [Nat.pow_succ]; cases b <;> simp <;> omega
      simp only [gate]
      split
      · rename_i endDigit
        rw [endDigit] at next
        exact ⟨gk,next⟩
      · exact ⟨gk,by omega,next⟩
  | wait g j e =>
    obtain ⟨gk,small⟩ := h
    simp only [gate]
    split
    · split
      · trivial
      · have more : g+1 < L.k := by omega
        have := L.grows _ more
        exact ⟨more,by unfold bits; omega,by decide⟩
    · exact ⟨gk,small⟩

/-- The last two labels are the saved answers. Inside each group we
rank all incomplete bit strings by length and then by value. -/
def tag : Option Bool → Nat
  | none => 0
  | some false => 1
  | some true => 2

def stride := 16*L.n-6

def index : Label → Nat × Nat
  | pair g d j e p => (g,6*(2^d+j-1) + 2*tag p + e.toNat)
  | wait g j e => (g,6*(2*L.n-1) + 2*j + e.toNat)
  | saved v => (L.k,v.toNat)

def code (s : Label) := (L.index s).1 * L.stride + (L.index s).2

theorem room : 2 ≤ 2*L.n := by
  have := L.grows 0 L.positive
  have := L.inside 0 L.positive
  omega

theorem pair_small {g d j : Nat} {e : Bool} {p : Option Bool}
    (h : L.legal (pair g d j e p)) :
    (L.index (pair g d j e p)).2 < 6*(2*L.n-1) := by
  obtain ⟨gk,dc,jd⟩ := h
  have le : 2^(d+1) ≤ 2*L.n :=
    Nat.le_trans (Nat.pow_le_pow_right (by decide) dc) (L.radix g gk)
  rw [Nat.pow_succ] at le
  have taglt : tag p ≤ 2 := by rcases p with _ | ⟨_|_⟩ <;> decide
  simp only [index]
  have lt : e.toNat ≤ 1 := by cases e <;> decide
  omega

theorem index_bound (s : Label) (h : L.legal s) :
    (L.index s).2 < L.stride ∧
    ((L.index s).1 < L.k ∨ ((L.index s).1 = L.k ∧ (L.index s).2 < 2)) := by
  have := L.room
  unfold stride
  cases s with
  | pair g d j e p =>
    have lt := L.pair_small h
    exact ⟨by omega,.inl h.1⟩
  | wait g j e =>
    have lt := Nat.lt_of_lt_of_le h.2 (L.radix g h.1)
    refine ⟨?_,.inl h.1⟩
    cases e <;> simp [index] <;> omega
  | saved v =>
    cases v <;> simp [index] <;> omega

theorem width (s : Label) (h : L.legal s) :
    L.code s < L.k*L.stride + 2 := by
  obtain ⟨small,g|⟨g,b⟩⟩ := L.index_bound s h
  · have a := Nat.mul_le_mul_right L.stride (show (L.index s).1 + 1 ≤ L.k from g)
    rw [Nat.succ_mul] at a
    unfold code
    omega
  · rw [code,g]; omega

theorem length_eq {a b i j : Nat} (hi : i < 2^a) (hj : j < 2^b)
    (same : 2^a+i-1 = 2^b+j-1) : a=b := by
  rcases Nat.lt_trichotomy a b with l|e|r
  · have le : 2^(a+1) ≤ 2^b := Nat.pow_le_pow_right (by decide) l
    rw [Nat.pow_succ] at le
    omega
  · exact e
  · have le : 2^(b+1) ≤ 2^a := Nat.pow_le_pow_right (by decide) r
    rw [Nat.pow_succ] at le
    omega

theorem index_unique {s y : Label} (hs : L.legal s) (hy : L.legal y)
    (he : L.index s = L.index y) : s = y := by
  cases s <;> cases y
  case pair.pair g d j e p g' d' j' e' p' =>
    have a : tag p ≤ 2 := by rcases p with _ | ⟨_|_⟩ <;> decide
    have b : tag p' ≤ 2 := by rcases p' with _ | ⟨_|_⟩ <;> decide
    have c : e.toNat ≤ 1 := by cases e <;> decide
    have f : e'.toNat ≤ 1 := by cases e' <;> decide
    simp only [index,Prod.mk.injEq] at he
    have eq : 2^d+j-1 = 2^d'+j'-1 := by omega
    have de := length_eq hs.2.2 hy.2.2 eq
    have pe : tag p = tag p' := by omega
    have ee : e = e' := by cases e <;> cases e' <;> simp [Bool.toNat] at * <;> omega
    have pp : p = p' := by
      rcases p with _ | ⟨_|_⟩ <;> rcases p' with _ | ⟨_|_⟩ <;> simp [tag] at *
    have gj : g = g' := he.1
    subst d'
    have := hs.2.2
    have je : j = j' := by omega
    rw [gj,je,ee,pp]
  case pair.wait =>
    have h := L.pair_small hs
    rw [he] at h
    simp [index] at h
    omega
  case wait.pair =>
    have h := L.pair_small hy
    rw [← he] at h
    simp [index] at h
    omega
  case wait.wait g j e g' j' e' =>
    cases e <;> cases e' <;> simp [index, Bool.toNat] at he ⊢ <;> omega
  case saved.saved e e' => cases e <;> cases e' <;> simp [index] at *
  all_goals simp only [legal,index,Prod.mk.injEq] at *; omega

theorem injective {s y : Label} (hs : L.legal s) (hy : L.legal y)
    (he : L.code s = L.code y) : s = y := by
  have a := (L.index_bound s hs).1
  have b := (L.index_bound y hy).1
  unfold code at he
  apply L.index_unique hs hy
  have fst : (L.index s).1 = (L.index y).1 := by
    rcases Nat.lt_trichotomy (L.index s).1 (L.index y).1 with l|e|r
    · have h := Nat.mul_le_mul_right L.stride (Nat.succ_le_of_lt l)
      rw [Nat.succ_mul] at h
      omega
    · exact e
    · have h := Nat.mul_le_mul_right L.stride (Nat.succ_le_of_lt r)
      rw [Nat.succ_mul] at h
      omega
  rw [fst] at he
  exact Prod.ext fst (Nat.add_left_cancel he)

#print axioms legal_step
#print axioms width
#print axioms injective
end Layout
end Grouped
