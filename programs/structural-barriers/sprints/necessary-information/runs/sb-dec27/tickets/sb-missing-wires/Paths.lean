import SparseTrace

/-! Interface of diagonal executions. Available ranks are the union
ranks. The terminal can be placed at L by declaring its table set full.
An exit is obtained by following table reads up to an address or halt.
The address and table sets are proof data. No gate sees an index for free. -/

namespace PartialRead
open Finset
open scoped Classical
noncomputable section
variable {I V : Type} [DecidableEq I] {n k m c L s : ℕ}

structure Paths (n L s : ℕ) (I V : Type) [DecidableEq I] where
  root : V
  stop : V
  rank : V → ℕ
  read : V → Finset I
  visit : (I → Bool) → I → ℕ → V
  A : (I → Bool) → I → Finset ℕ
  H : (I → Bool) → I → Finset ℕ
  live : (I → Bool) → I → Prop
  p : (I → Bool) → I → ℕ
  leave : (I → Bool) → V → V
  answer : (I → Bool) → I → Bool
  start : ∀ x i, visit x i 0 = root ∧ 0 ∉ H x i
  ranked : ∀ x i t, t ≤ L → t ∉ H x i → rank (visit x i t) = t
  beyond : ∀ x i t, L < t → visit x i t = stop
  holes : ∀ x i, (H x i).card ≤ s
  addresses : ∀ x i, (A x i).card ≤ 2*n
  pivot : ∀ x i, live x i → p x i < L ∧ p x i ∉ A x i
  progress : ∀ x i a t, a ≤ t → a ∉ H x i → t ∉ H x i →
    read (visit x i a) ⊆ read (visit x i t) ∧
      (read (visit x i t) \ read (visit x i a)).card ≤ t-a
  seen : ∀ x i, live x i → ∀ t, t ∉ H x i → (i ∈ read (visit x i t) ↔ p x i < t)
  at_address : ∀ x i a, a ∈ A x i → leave x (visit x i a) = visit x i a
  segment : ∀ x i a, a < L → a ∉ H x i → a ∉ A x i →
    let w := leave x (visit x i a)
    let t := rank w
    a < t ∧ t ≤ L ∧ t ∉ H x i ∧ visit x i t = w ∧ (t = L ∨ t ∈ A x i) ∧
      ∀ y ∈ A x i, a ≤ y → t ≤ y
  prior : ∀ x y i t, t < L → t ∉ H x i →
    (∀ j ∈ read (visit x i t), x j = y j) →
    visit y i t = visit x i t ∧ (∀ a ≤ t, a ∈ H y i ↔ a ∈ H x i) ∧
      ∀ a ≤ t, a ∈ A y i ↔ a ∈ A x i
  later : ∀ x y i t, t ≤ L → t ∉ H x i → t ∉ H y i → visit x i t = visit y i t →
    (∀ j, j ∉ read (visit x i t) → x j = y j) → answer x i = answer y i
  skip : ∀ x y i, ¬ live x i → (∀ j, j ≠ i → x j = y j) →
    ¬ live y i ∧ answer x i = answer y i ∧ H x i = H y i ∧ A x i = A y i ∧
      visit x i = visit y i

namespace Paths
variable (P : Paths n L s I V)

def early (k : ℕ) (x : I → Bool) (i : I) : Prop :=
  P.live x i ∧ (P.p x i < 2^(n-k) ∨
    ∃ a ∈ P.A x i, a < P.p x i ∧ P.p x i ≤ a + 2^(n-k))

def lag (x : I → Bool) (v : V) := P.rank (P.leave x v) - P.rank v

variable [Fintype I]
def good (k : ℕ) (x : I → Bool) := univ.filter (P.early k x)

/-- Separate direct capacity from the number of address positions
that can spoil a comparison. -/
structure Prices (k m c : ℕ) where
  D : (I → Bool) → V → Finset I
  short : (I → Bool) → I → Finset ℕ
  cost : ∀ x v, (D x v).card ≤ 2^(n-k)
  count : ∀ x i, (short x i).card ≤ 2*2^c*m
  charge : ∀ x i, P.live x i → ∀ t, t ∉ P.H x i → t ≤ P.p x i →
    ∀ a ∈ P.A x i, t ≤ a → (∀ y ∈ P.A x i, t ≤ y → a ≤ y) →
    i ∈ D x (P.visit x i t) ∨ a ∈ short x i

def publicPrices (k m c : ℕ) (bound : n ≤ 2^c*m) : P.Prices k m c where
  D := fun _ _ => ∅
  short := P.A
  cost := fun _ _ => Nat.zero_le _
  count := fun x i => (P.addresses x i).trans (by rw [Nat.mul_assoc]; omega)
  charge := fun _ _ _ _ _ _ _ ha _ _ => Or.inr ha

def trace (price : P.Prices k m c) (small : 32*s ≤ 2^(n-k)) (x : I → Bool) :
    SparseTrace n k m c L (P.good k x) V where
  root := P.root
  stop := P.stop
  rank := P.rank
  lag := P.lag x
  read := P.read
  visit := P.visit x
  p := P.p x
  H := P.H x
  A := price.short x
  D := price.D x
  start := fun i _ => P.start x i
  ranked := fun i _ => P.ranked x i
  beyond := fun i _ => P.beyond x i
  progress := fun i _ => P.progress x i
  seen := fun i hi => P.seen x i (mem_filter.mp hi).2.1
  range := fun i hi => (P.pivot x i (mem_filter.mp hi).2.1).1
  holes := fun i _ => (Nat.mul_le_mul_left _ (P.holes x i)).trans small
  few := fun i _ => price.count x i
  capacity := price.cost x
  next := by
    intro i hi t ht hp low
    obtain ⟨live, near⟩ := (mem_filter.mp hi).2
    obtain ⟨a,ha,ap,pa⟩ := near.resolve_left (not_lt.mpr hp)
    have ta : t ≤ a := by omega
    by_cases atAddr : t ∈ P.A x i
    · -- In use these ranks were already discarded by the offset test.
      have h := price.charge x i live t ht (by omega) t atAddr le_rfl (fun _ _ h => h)
      rcases h with h|h
      · exact Or.inl h
      have hz := P.at_address x i t atAddr
      exact Or.inr (by rw [lag, hz, Nat.sub_self, Nat.add_zero]; exact ⟨h, by omega⟩)
    have hl := (P.pivot x i live).1
    obtain ⟨h₁, _, _, _, last, lowExit⟩ := P.segment x i t (by omega) ht atAddr
    have exit_le := lowExit _ ha ta
    have ha' := last.resolve_left (by omega)
    have priceHere := price.charge x i live t ht (by omega) _ ha' h₁.le lowExit
    rw [lag, P.ranked x i t (by omega) ht, Nat.add_sub_of_le h₁.le]
    exact priceHere.imp_right fun h => ⟨h, by omega⟩

#print axioms trace
end Paths
end
end PartialRead
