import Rows
import Mathlib.Data.Finset.Card

/-! After the shared updates, send one bit per large split.
The reader need not know either list. -/
noncomputable section
namespace Anchor
open Classical
variable {E I Y : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (active : I → Y → Prop) (M : I → Y → Bool)

def side (J : Finset I) (y : Y) (b : Bool) : Finset I :=
  J.filter fun i => active i y ∧ M i y = b

def large (t : ℕ) (J : Finset I) : Set Y :=
  {y | ∀ b, t < (side active M J y b).card}

def removeSide (t : ℕ) (J : Finset I) (b : Bool) : Finset I :=
  if h : (large active M t J).Nonempty then J \ side active M J h.some b else J

def small (t : ℕ) (J : Finset I) : Prop :=
  ∀ y, ∃ b, (side active M J y b).card ≤ t

def unanimous (S : Set I) : Prop :=
  ∀ y i, i ∈ S → active i y → ∀ j, j ∈ S → active j y → M i y = M j y

variable {S : Set I}

lemma missing (h : unanimous active M S) (y : Y) :
    ∃ b, ∀ i ∈ S, active i y → M i y ≠ b := by
  by_cases existsTrue : ∃ i ∈ S, active i y
  · obtain ⟨i, hi, ha⟩ := existsTrue
    refine ⟨!(M i y), fun j hj hb => ?_⟩
    rw [h y j hj hb i hi ha]
    cases M i y <;> decide
  · exact ⟨false, fun i hi ha => False.elim (existsTrue ⟨i, hi, ha⟩)⟩

lemma peel (h : unanimous active M S) (t : ℕ) (J : Finset I) (covers : S ⊆ ↑J) :
    ∃ bits : List Bool, bits.length * (t + 1) ≤ J.card ∧
      S ⊆ ↑(bits.foldl (removeSide active M t) J) ∧
      small active M t (bits.foldl (removeSide active M t) J) := by
  induction J using Finset.strongInductionOn with
  | _ J ih =>
    by_cases has : (large active M t J).Nonempty
    · obtain ⟨b, miss⟩ := missing active M h has.some
      let D := side active M J has.some b
      have many : t < D.card := has.some_mem b
      have inside : D ⊆ J := Finset.filter_subset _ _
      have sum := Finset.card_sdiff_add_card_eq_card inside
      have sub : J \ D ⊂ J := by
        exact ⟨Finset.sdiff_subset, fun incl => by
          have := Finset.card_le_card incl
          omega⟩
      have keep : S ⊆ ↑(J \ D) := by
        intro i hi
        refine Finset.mem_sdiff.mpr ⟨covers hi, fun hd => ?_⟩
        obtain ⟨_, ha, he⟩ := Finset.mem_filter.mp hd
        exact miss i hi ha he
      obtain ⟨l, cost, safe, tiny⟩ := ih _ sub keep
      refine ⟨b :: l, ?_, ?_⟩
      · rw [List.length_cons, Nat.add_mul, one_mul]
        omega
      · rw [List.foldl_cons, show removeSide active M t J b = J \ D by
          unfold removeSide
          rw [dif_pos has]]
        exact ⟨safe, tiny⟩
    · have stop : small active M t J := by
        intro y
        by_contra! hy
        exact has ⟨y, hy⟩
      exact ⟨[], by simp, covers, stop⟩

variable (d : I → Y → E)

def table (v : E) (i : I) (y : Y) := predict v (d i y)

/-- The supplier chooses both strings with no access to the estimate g.
Every close g decodes the same whole predictor and the same remaining set. -/
theorem encoded (H : E) (m : margins active d S H) (hh : ‖H‖ ≤ 1)
    (agree : unanimous active (table d H) S) (t : ℕ) (U : Finset I) (all : S ⊆ ↑U) :
    ∃ (rows : List I) (bits : List Bool), rows.length ≤ 37 ∧ bits.length ≤ U.card / (t+1) ∧
    ∀ g : E, ‖H - g‖ ≤ 1/200 →
      let v := rows.foldl (update active d g) 0
      let J := bits.foldl (removeSide active (table d v) t) U
      v = rows.foldl (update active d H) 0 ∧ correct active d S H v ∧
        S ⊆ ↑J ∧ small active (table d v) t J := by
  obtain ⟨rows, cost, eq, sync⟩ := synchronize active d m hh
  let v := rows.foldl (update active d H) 0
  have same : unanimous active (table d v) S := by
    intro y i hi a j hj b
    change predict v _ = predict v _
    rw [show predict v (d i y) = predict H (d i y) from eq i hi y a,
        show predict v (d j y) = predict H (d j y) from eq j hj y b]
    exact agree y i hi a j hj b
  obtain ⟨bits, bound, safe, tiny⟩ := peel active (table d v) same t U all
  refine ⟨rows, bits, cost, (Nat.le_div_iff_mul_le (Nat.succ_pos _)).mpr bound, ?_⟩
  intro g hg
  rw [sync g hg]
  exact ⟨rfl, eq, safe, tiny⟩

#print axioms missing
#print axioms peel
#print axioms encoded
end Anchor
