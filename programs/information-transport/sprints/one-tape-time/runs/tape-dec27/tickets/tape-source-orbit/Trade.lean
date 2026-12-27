import Collisions

/-!
Both hybrids are outside the entire YES catalogue before schedules
are counted. Each schedule can choose which one to accept.
-/
namespace OrbitTrade
open Finset
open scoped Classical
noncomputable section

variable {W J Ω : Type} [Fintype J] [Fintype Ω] {q L : ℕ}

theorem twoOutside (Y : Finset W) (x z : J → W)
    (ix : Function.Injective x) (iz : Function.Injective z)
    (room : 2*Y.card < Fintype.card J) :
    ∃ m, x m ∉ Y ∧ z m ∉ Y := by
  let bad (f : J → W) := univ.filter fun i => f i ∈ Y
  have cost (f : J → W) (inj : Function.Injective f) : (bad f).card ≤ Y.card :=
    card_le_card_of_injOn f (fun i hi => (mem_filter.mp hi).2) inj.injOn
  by_contra! h
  have cover : univ ⊆ bad x ∪ bad z := by
    intro i hi
    by_cases e : x i ∈ Y
    · exact mem_union_left _ (mem_filter.mpr ⟨hi,e⟩)
    exact mem_union_right _ (mem_filter.mpr ⟨hi,h i e⟩)
  have le := (card_le_card cover).trans ((card_union_le _ _).trans
    (Nat.add_le_add (cost _ ix) (cost _ iz)))
  rw [card_univ] at le
  omega

structure Branch (W : Type) where
  guard : W → Prop
  score : W → ℝ

def Branch.pass (B : Branch W) (x : W) := B.guard x ∧ 0 ≤ B.score x

def preserves (B : Branch W) (a b y z : W) :=
  B.guard a → B.guard b →
    B.guard y ∧ B.guard z ∧ B.score y + B.score z = B.score a + B.score b

theorem trade {B : Branch W} {a b y z : W} (h : preserves B a b y z)
    (u : B.pass a) (v : B.pass b) : B.pass y ∨ B.pass z := by
  obtain ⟨yok,zok,eq⟩ := h u.1 v.1
  by_cases good : 0 ≤ B.score y
  · exact Or.inl ⟨yok,good⟩
  · exact Or.inr ⟨zok,by linarith only [u.2,v.2,eq,good]⟩

theorem unionBound (w : Ω → ℝ) (pos : ∀ o, 0 ≤ w o) (R P Q : Ω → Prop)
    (sub : ∀ o, R o → P o ∨ Q o) :
    mass w R ≤ mass w P + mass w Q := by
  unfold mass
  rw [sum_filter,sum_filter,sum_filter,← sum_add_distrib]
  refine sum_le_sum fun o _ => ?_
  specialize sub o
  specialize pos o
  split_ifs <;> first | linarith | tauto

variable (w : Ω → ℝ) (B : Ω → Fin q → Branch W)

def accepts (x : W) (o : Ω) := ∃ b, (B o b).pass x

/-- The two injections may depend on the pair. They do not depend on
the schedule. Guards and signed costs may differ across schedules. -/
theorem forced (Y : Finset W) (X : Fin L → W)
    (room : 2*Y.card < Fintype.card J)
    (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1) (two : 2 ≤ L)
    (comp : ∀ i, 1/2 ≤ mass w (accepts B (X i)))
    (swap : ∀ i j, i ≠ j → ∃ y z : J → W, Function.Injective y ∧ Function.Injective z ∧
      ∀ m o b, preserves (B o b) (X i) (X j) (y m) (z m)) :
    ∃ y, y ∉ Y ∧ (L:ℝ) - 2*q ≤ 2*(L*(L-1:ℝ)) * mass w (accepts B y) := by
  let P (o : Ω) (i : Fin L) (b : Fin q) := (B o b).pass (X i)
  obtain ⟨i,j,ne,large⟩ := collision w P pos tot two comp
  obtain ⟨y,z,iy,iz,ok⟩ := swap i j ne
  obtain ⟨m,ny,nz⟩ := twoOutside Y y z iy iz room
  have sub (o : Ω) (hit : together (P o) (i,j)) :
      accepts B (y m) o ∨ accepts B (z m) o := by
    obtain ⟨b,u,v⟩ := hit
    rcases trade (ok m o b) u v with l|r
    · exact Or.inl ⟨b,l⟩
    · exact Or.inr ⟨b,r⟩
  have h := unionBound w pos _ _ _ sub
  have nn : 0 ≤ (L:ℝ) * (L-1) := by
    have l : (2:ℝ) ≤ L := by exact_mod_cast two
    exact mul_nonneg (by linarith) (by linarith)
  have sum := large.trans (mul_le_mul_of_nonneg_left h nn)
  rcases le_total (mass w (accepts B (y m))) (mass w (accepts B (z m))) with yz|zy
  · exact ⟨z m,nz,by linarith only [sum,mul_le_mul_of_nonneg_left yz nn]⟩
  · exact ⟨y m,ny,by linarith only [sum,mul_le_mul_of_nonneg_left zy nn]⟩

end
end OrbitTrade
#print axioms OrbitTrade.twoOutside
#print axioms OrbitTrade.trade
#print axioms OrbitTrade.unionBound
#print axioms OrbitTrade.forced
