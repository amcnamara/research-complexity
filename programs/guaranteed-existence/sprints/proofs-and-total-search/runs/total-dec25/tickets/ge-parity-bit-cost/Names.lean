import Cover

/-! Arbitrary pointer functions include independently computed bits of
public names. The decoder has one causal tree after its own initial view. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
abbrev Tag (t : ℕ) := Fin t → Word
variable {t r n : ℕ}

def eraseSite (t : ℕ) : Cuts t (Tag t) := fun i =>
  { toFun := fun x j => if j = i then 0 else x j
    map_add' := by
      intro x y; funext j; by_cases h : j = i <;> simp [h]
    map_smul' := by
      intro c x; funext j; by_cases h : j = i <;> simp [h] }

theorem separate (t : ℕ) : Separate (eraseSite t) := by
  intro i j ne v van
  funext h
  by_cases e : h = j
  · subst h
    have z := congrFun van j
    simpa [eraseSite,Ne.symm ne] using z.symm
  simp [eraseSite,e]

def rule (t : ℕ) : Rule t (Tag t) := fun z i c => z i ≠ 0 ↔ c = 0

theorem rejects_pair (z : Tag t) (i : Fin t) : ∃ c, ¬ rule t z i c := by
  by_cases e : z i = 0
  · exact ⟨0,by simp [rule,e]⟩
  exact ⟨(1,0),by simp [rule,e]⟩

abbrev Instance (t : ℕ) := Problem t (Tag t)
abbrev Name (t : ℕ) (W : Type) := W → Instance t → Option W
variable {W : Type} [Fintype W]

def retained (s p : Name t W) (x : Instance t) (v w : W) : ℝ :=
  bit (s v x = some w ∧ p w x = some v)

def balance (s p : Name t W) (v : W) (x : Instance t) :=
  (∑ w, retained s p x w v) - ∑ w, retained s p x v w

theorem another (s p : Name t W) (root : W) (x : Instance t)
    (source : balance s p root x = -1) :
    ∃ v, v ≠ root ∧ balance s p v x ≠ 0 := by
  have total : ∑ v, balance s p v x = 0 := by
    unfold balance
    rw [sum_sub_distrib,sum_comm,sub_self]
  by_contra none
  have rest (b) (_ : b ∈ (univ : Finset W)) (ne : b ≠ root) : balance s p b x = 0 :=
    Classical.byContradiction fun nz => none ⟨b,ne,nz⟩
  rw [sum_eq_single_of_mem root (mem_univ _) rest,source] at total
  norm_num at total

def Correct (root : W) (w : W → Tag t) (s p : Name t W)
    (H : W → Decoder (eraseSite t) n r) := ∀ v, v ≠ root → ∀ x, balance s p v x ≠ 0 →
      good (eraseSite t) (rule t) x (answer (w v) (H v) x)

theorem endpoint (root : W) (w : W → Tag t) (s p : Name t W)
    (H : W → Decoder (eraseSite t) n r)
    (source : ∀ x, balance s p root x = -1) (correct : Correct root w s p H) :
    1 ≤ ((Fintype.card W - 1 : ℕ) : ℝ) * (2^n+1) * (3/4)^(t-r-n-1) := by
  let I := {v : W // v ≠ root}
  have card : Fintype.card I = Fintype.card W - 1 := by
    unfold I
    rw [Fintype.card_subtype_compl (fun v => v = root),Fintype.card_subtype_eq]
  rw [← card]
  refine compact_bound (separate t) rejects_pair (fun v : I => w v) (fun v => H v) ?_
  intro x
  obtain ⟨v,hv,report⟩ := another s p root x (source x)
  exact ⟨⟨v,hv⟩,correct v hv x report⟩

#print axioms NameBits.endpoint
end
end NameBits
