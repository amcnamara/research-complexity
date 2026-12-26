import Std

namespace BandExtraction

abbrev Word (A : Type) := A → Prop

variable {A : Type}

def Extends (x y : Word A) := ∀ j, x j → y j
def Complete (P N : Word A) := ∀ j, P j ∨ N j
def Supports (P N y : Word A) := Extends y P ∧ Extends (fun j => ¬ y j) N

/-- Under completeness the largest allowed subword is P itself. -/
theorem witness (f : Word A → Prop) (mono : ∀ y z, Extends y z → f y → f z)
    (P N : Word A) (complete : Complete P N) :
    (∃ y, Supports P N y ∧ f y) ↔ f P := by
  constructor
  · rintro ⟨y, h, hy⟩
    exact mono _ _ h.1 hy
  · intro hp
    exact ⟨P, ⟨fun _ h => h, fun j h => (complete j).resolve_left h⟩, hp⟩

/-- Transfer from the exact complement via positivity of the lifted call. -/
theorem liftYes (f : Word A → Prop) (C : Word A → Word A → Prop)
    (exactCall : ∀ y, C y (fun j => ¬ y j) ↔ f y)
    (positive : ∀ y z p n, Extends y p → Extends z n → C y z → C p n)
    (P N : Word A) (served : ∃ y, Supports P N y ∧ f y) :
    C P N := by
  obtain ⟨y, ⟨p, n⟩, fy⟩ := served
  exact positive _ _ _ _ p n ((exactCall y).mpr fy)

/-- A cap of zero makes any ordinary call safe at an enabled upper no. -/
theorem exactNo (f : Word A → Prop) (mono : ∀ y z, Extends y z → f y → f z)
    (C : Word A → Word A → Prop)
    (exactCall : ∀ y, C y (fun j => ¬ y j) ↔ f y)
    (x P N : Word A) (complete : Complete P N) (mask : Extends P x)
    (clear : ∀ j, ¬ (P j ∧ N j)) (no : ¬ f x) : ¬ C P N := by
  have h : N = fun j => ¬ P j := by
    funext j
    exact propext ⟨fun hn hp => clear j ⟨hp, hn⟩, (complete j).resolve_left⟩
  rw [h, exactCall]
  exact fun hp => no (mono _ _ mask hp)

variable {I S : Type}

/-- flag tests only the preprocessor. The detector may have a gap. -/
def flag (repair : Prop) (enabled detected : I → Prop) :=
  repair ∨ ∃ i, enabled i ∧ detected i

/-- The low repair and low rails are sampled on punctures. All propagate to
    one full word at the SAME prefix. The last premise is the packing bound. -/
theorem yesFlag (B : Nat) (R : Prop) (T D : I → Prop) (count : I → Nat)
    (lowR : S → Prop) (lowT served : I → S → Prop) (lowCount : I → S → Nat)
    (propagateR : ∀ s, lowR s → R)
    (propagateT : ∀ i s, lowT i s → T i)
    (propagateC : ∀ i s, lowCount i s ≤ count i)
    (detect : ∀ i, B < count i → D i)
    (low : ∀ s, lowR s ∨ ∃ i, lowT i s ∧ (served i s ∨ B < lowCount i s))
    (packing : (∀ i, T i → count i ≤ B) →
      ¬ (∀ s, ∃ i, lowT i s ∧ served i s)) : flag R T D := by
  apply Classical.byContradiction
  intro off
  have small : ∀ i, T i → count i ≤ B := by
    intro i ti
    exact Nat.le_of_not_gt (fun h => off (.inr ⟨i, ti, detect i h⟩))
  apply packing small
  intro s
  rcases low s with r | ⟨i, ti, h⟩
  · exact False.elim (off (.inl (propagateR s r)))
  · have bound := Nat.le_trans (propagateC i s) (small i (propagateT i s ti))
    exact ⟨i, ti, h.resolve_right (Nat.not_lt.mpr bound)⟩

theorem noFlag (b : Nat) (R : Prop) (T D : I → Prop) (count : I → Nat)
    (off : ¬ R) (cap : ∀ i, T i → count i ≤ b)
    (reject : ∀ i, count i ≤ b → ¬ D i) : ¬ flag R T D := by
  rintro (r | ⟨i, ti, di⟩)
  · exact off r
  · exact reject i (cap i ti) di

/-- B here is the fixed active weight at data zero and full switches. -/
theorem prefixArithmetic {B m j d u v p : Nat}
    (fit : B + m ≤ u) (hj : j ≤ m) (punctures : d ≤ B)
    (gap : u + d ≤ v) (high : v ≤ p) :
    m ≤ u - B + d ∧ u - B + d ≤ v - B ∧ v - B ≤ p ∧
    (u - B + d) - j = u - (B + j - d) ∧
    v - B - j = v - (B + j) ∧
    v - B - (u - B + d) = v - u - d ∧
    v - B + d ≤ p ∧ v - B + d - j = v - (B + j - d) := by
  omega

#print axioms witness
#print axioms liftYes
#print axioms exactNo
#print axioms yesFlag
#print axioms noFlag
#print axioms prefixArithmetic

end BandExtraction
