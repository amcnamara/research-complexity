import Capacity
import Mathlib.Data.Nat.Log
import Mathlib.Data.Finset.Max

open Finset
namespace PrescribedLoss

/-- Starts and ends use zero-based positions. f p is the integer budget
after p positions. mass is the integer version of (3) on [a,b). -/
structure Input (k : ℕ) where
  A : Finset ℕ
  dest : ℕ → ℕ
  f : ℕ → ℕ
  mono : Monotone f
  pair : ∀ i ∈ A, i < dest i ∧ dest i < k ∧ dest i ∉ A
  mass : ∀ a b : ℕ, a ≤ b → b ≤ k →
    (A.filter (fun i => a ≤ i ∧ dest i < b)).card + 1 < 2^(f b - f a + 1)

namespace Input
variable {k : ℕ} (g : Input k)

def edges (i j : ℕ) : Prop := i ∈ g.A ∧ j = g.dest i
def u (i : ℕ) := 3*g.f i
def h (i : ℕ) := g.f (g.dest i + 1) - g.f i
def choose (i : ℕ) : Slot :=
  let z := Nat.log 2 (g.h i)
  let d := 2^z
  ⟨z,(g.u i + d - 1)/d+1⟩
def part (D : Slot) := g.A.filter (fun i => g.choose i = D)
def ranks (i : ℕ) := ((g.part (g.choose i)).filter (· ≤ i)).card

theorem width (i : ℕ) (hi : i ∈ g.A) : 1 ≤ g.h i := by
  obtain ⟨ij,jk,_⟩ := g.pair i hi
  have p := g.mass i (g.dest i + 1) (by omega) jk
  have non : 0 < (g.A.filter (fun a => i ≤ a ∧ g.dest a < g.dest i + 1)).card :=
    card_pos.mpr ⟨i,mem_filter.mpr ⟨hi,le_rfl,by omega⟩⟩
  change _ < 2^(g.h i + 1) at p
  by_contra hn
  have eq : g.h i = 0 := by omega
  rw [eq] at p
  change _ < 2 at p
  omega

/-- The precise rounding in (4) matters at the left endpoint. -/
theorem geometry (i : ℕ) (hi : i ∈ g.A) (D : Slot) (eq : g.choose i = D) :
    start D < g.u i + 2*len D ∧ g.u i + len D ≤ start D ∧
    stop D ≤ g.u (g.dest i + 1) ∧ g.u (g.dest i + 1) + 3 ≤ start D + 5*len D := by
  have w := g.width i hi
  have lower : len D ≤ g.h i := by
    rw [← eq]
    exact Nat.pow_log_le_self 2 (by omega)
  have upper : g.h i < 2*len D := by
    have h := Nat.lt_pow_succ_log_self (by decide : 1 < 2) (g.h i)
    rw [pow_succ, Nat.mul_comm] at h
    rw [← eq]
    exact h
  have a : start D = len D * ((g.u i + len D - 1) / len D) + len D := by
    rw [← eq, start]
    exact Nat.mul_succ _ _
  have p := lenPos D
  have div := Nat.mod_add_div (g.u i + len D - 1) (len D)
  have rem := Nat.mod_lt (g.u i + len D - 1) p
  have total : g.u (g.dest i + 1) = g.u i + 3*g.h i := by
    have := g.mono (show i ≤ g.dest i + 1 by have := (g.pair i hi).1; omega)
    unfold u h
    omega
  unfold stop
  omega

theorem contains (D : Slot) (e : D ∈ g.A.image g.choose) : (g.part D).Nonempty := by
  obtain ⟨i,hi,eq⟩ := mem_image.mp e
  exact ⟨i,mem_filter.mpr ⟨hi,eq⟩⟩

theorem index (D : Slot) {i : ℕ} (hi : i ∈ g.part D) : g.choose i = D :=
  (mem_filter.mp hi).2

theorem ordered (D : Slot) (i : ℕ) (hi : i ∈ g.part D) (p : ℕ)
    (hp : p ∈ g.part D) (lt : i < p) : g.ranks i < g.ranks p := by
  unfold ranks
  rw [g.index D hi, g.index D hp]
  apply card_lt_card
  constructor
  · intro x hx
    exact mem_filter.mpr ⟨(mem_filter.mp hx).1,(mem_filter.mp hx).2.trans lt.le⟩
  · intro rev
    have m := rev (mem_filter.mpr ⟨hp,le_rfl⟩)
    exact (not_le_of_gt lt) (mem_filter.mp m).2

theorem totalRanks (D : Slot) (e : D ∈ g.A.image g.choose) :
    ∑ p ∈ g.part D, g.ranks p ≤ 2^(5*len D) := by
  obtain ⟨i,hi,first⟩ := exists_min_image (g.part D) id (g.contains D e)
  obtain ⟨j,hj,last⟩ := exists_max_image (g.part D) g.dest (g.contains D e)
  have ii := (mem_filter.mp hi).1
  have jj := (mem_filter.mp hj).1
  have a := (g.geometry i ii D (g.index _ hi)).1
  have b := (g.geometry j jj D (g.index _ hj)).2.2.2
  have left : i ≤ j := first j hj
  obtain ⟨ord,right,_⟩ := g.pair j jj
  have mass := g.mass i (g.dest j+1) (by omega) right
  have incl : g.part D ⊆ g.A.filter (fun x => i ≤ x ∧ g.dest x < g.dest j+1) := by
    intro x hx
    exact mem_filter.mpr ⟨(mem_filter.mp hx).1,first x hx,Nat.lt_succ_of_le (last x hx)⟩
  let z := g.f (g.dest j+1) - g.f i + 1
  have n : (g.part D).card ≤ 2^z :=
    (card_le_card incl).trans ((Nat.le_succ _).trans mass.le)
  have enough : z + z ≤ 5*len D := by
    have := lenPos D
    have := g.mono (show i ≤ g.dest j+1 by omega)
    unfold u at a b
    unfold z
    omega
  have sum := sum_le_card_nsmul (g.part D) g.ranks (g.part D).card (by
    intro x hx
    unfold ranks
    rw [g.index _ hx]
    exact card_le_card (filter_subset _ _))
  rw [nsmul_eq_mul, Nat.cast_id] at sum
  apply (sum.trans (Nat.mul_le_mul n n)).trans
  rw [← pow_add]
  exact pow_le_pow_right₀ (by decide) enough

def layout : Layout g.edges (3*g.f k) where
  s := g.A.image g.choose
  u := g.u
  rank := g.ranks
  part := g.part
  mono := fun _ _ le => Nat.mul_le_mul_left 3 (g.mono le)
  last := by
    intro D d
    obtain ⟨i,hi,eq⟩ := mem_image.mp d
    exact (g.geometry i hi D eq).2.2.1.trans
      (Nat.mul_le_mul_left 3 (g.mono (g.pair i hi).2.1))
  buffer := fun D _ i hi => (g.geometry i (mem_filter.mp hi).1 D (g.index _ hi)).2.1
  order := fun E _ => g.ordered E
  bound := g.totalRanks
  assign := by
    rintro i j ⟨hi,rfl⟩ _
    have geo := g.geometry i hi (g.choose i) rfl
    refine ⟨g.choose i,mem_image_of_mem _ hi,mem_filter.mpr ⟨hi,rfl⟩,
      fun E _ hE => (g.index E hE).symm,geo.1,geo.2.2.1,?_⟩
    intro mem
    obtain ⟨D,_,hd⟩ := mem_biUnion.mp mem
    exact (g.pair i hi).2.2 (mem_filter.mp hd).1

theorem prescribed :
    ∃ S ⊆ (range k).powerset, Legal g.edges S ∧ 2^k ≤ 2^(24*g.f k) * S.card :=
  capacity k (g.f k) g.layout

#print axioms width
#print axioms geometry
#print axioms ordered
#print axioms totalRanks
#print axioms layout
#print axioms prescribed
end Input
end PrescribedLoss
