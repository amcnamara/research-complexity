import Encoding

/-! Every admissible graph gives a lower-bound model on exactly its own
gate set. No acyclicity or legality requirement is imposed on a splice of
two different assignments. -/
namespace Threshold
open scoped Classical
noncomputable section

namespace Encoding
variable {n k : ℕ} {G : Type} (hn : 0 < n) (P : Graph G)

lemma closed {a : Env n} {t : R n} {p u} (hit : Revisit.Tree.Reaches a t p u)
    (named : ∃ g, code hn (P.expand g) = t) :
    ∃ g, code hn (P.expand g) = u := by
  induction hit with
  | here => exact named
  | @step w f _ _ _ ih =>
    apply ih
    obtain ⟨g,hg⟩ := named
    rw [Graph.expand] at hg
    split at hg
    · contradiction
    rename_i wire children _
    cases wire <;> rw [code] at hg <;> cases hg <;> exact ⟨_,rfl⟩

lemma table_once (l : List ℕ) (p : l.Perm (List.range (2^n))) (i : I n) :
    (l.map (pick (Nat.two_pow_pos n))).count i = 1 := by
  have h (j) (hj : j ∈ l) : (pick (Nat.two_pow_pos n) j).val = j :=
    Nat.mod_eq_of_lt (List.mem_range.mp (p.mem_iff.mp hj))
  apply List.count_eq_one_of_mem
  · refine (p.symm.nodup List.nodup_range).map_on ?_
    intro x hx y hy e
    exact (h x hx).symm.trans ((congrArg Fin.val e).trans (h y hy))
  exact List.mem_map.mpr ⟨i.val,p.mem_iff.mpr (List.mem_range.mpr i.isLt),pick_val _ i⟩

lemma addrSize : Fintype.card (A n) = 2*n := by
  simp [A,Fintype.card_prod,Nat.mul_comm]

lemma cellSize : Fintype.card (I n) = 2^n := Fintype.card_fin _

lemma legal (ok : Admissible n k P) :
    Revisit.Tree.Legal (code hn (P.expand P.root)) (Sum.inr : I n → W n) k := by
  have facts (a : Env n) := trace hn (P.expand P.root) a
  have tab (a : Env n) (i : I n) :
      (Revisit.cells ((code hn (P.expand P.root)).wires a)).count i = 1 := by
    rw [(facts a).2.1]
    exact table_once _ (ok.cells _) i
  constructor
  · intro a w
    cases w with
    | inl z =>
      obtain ⟨j,b⟩ := z
      have h := (facts a).2.2 (j.val,b) (ok.cover _ _ j.isLt b)
      rw [pick_val _ j] at h
      exact h
    | inr i =>
      exact (Revisit.mem_cells _ _).mp (List.count_pos_iff.mp (by rw [tab]; decide))
  · intro a
    have le := ok.bound (extend hn a)
    have length := (ok.cells (extend hn a)).length_eq
    rw [List.length_range] at length
    rw [(facts a).1,Fintype.card_sum,addrSize,cellSize]
    unfold Graph.execute at le length
    omega
  intro a i
  rw [← Revisit.count_cells,tab]

lemma correct (ok : Admissible n k P) (i : I n) (v : I n → Bool) :
    (code hn (P.expand P.root)).result (Revisit.diag equal i v) = v i := by
  rw [result]
  change (P.execute (extend hn (Revisit.diag equal i v))).out = v i
  obtain ⟨eq,idx⟩ := diagonal hn i v
  rw [Bool.eq_iff_iff,ok.exact,and_iff_right eq,idx]
  change v (pick (Nat.two_pow_pos n) i.val) = true ↔ v i = true
  rw [pick_val]

def model (ok : Admissible n k P) : Revisit.Model (A n) (I n) G k where
  top := code hn (P.expand P.root)
  suffix g := code hn (P.expand g)
  address := equal
  closed _ _ _ hit := closed hn P hit ⟨P.root,rfl⟩
  legal := legal hn P ok
  correct := correct hn P ok

end Encoding

theorem lower {G : Type} [Fintype G] {n k : ℕ} (hn : 0 < n)
    (P : Graph G) (ok : Admissible n k P) :
    n * 2^n ≤ 1014 * (2^k * Fintype.card G) :=
  (Encoding.model hn P ok).lower n Encoding.addrSize Encoding.cellSize

#print axioms lower
end
end Threshold
