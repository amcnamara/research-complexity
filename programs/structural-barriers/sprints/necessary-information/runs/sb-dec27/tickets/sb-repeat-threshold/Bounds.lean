import Inventory

/-! Even syntactically unreachable branches use legal indices. -/
namespace Threshold

def Wire.valid (n h : ℕ) : Wire → Prop
  | .addr j _ => j < n
  | .cell j => j < h

namespace Tree

def valid (n h : ℕ) : Tree → Prop
  | done _ => True
  | ask w f => w.valid n h ∧ ∀ b, (f b).valid n h

variable {n h : ℕ}

lemma skip_valid {w : Wire} {u : Tree} (hw : w.valid n h) (hu : u.valid n h) :
    (skip w u).valid n h := by
  rw [skip,valid]
  exact ⟨hw,fun _ => hu⟩

lemma scan_valid {cs : List ℕ} {u : Tree} (hc : ∀ c ∈ cs, c < h) (hu : u.valid n h) :
    (scan cs u).valid n h := by
  induction cs with
  | nil => exact hu
  | cons j js ih =>
    apply skip_valid (w := .cell j)
    · exact hc j List.mem_cons_self
    exact ih (fun c hh => hc c (List.mem_cons_of_mem _ hh))

lemma finish_valid (l : ℕ) (b : Bool) : (finish h l b).valid n h := by
  unfold finish
  apply scan_valid
  · intro c hc
    obtain ⟨lo,hi⟩ := List.mem_range'_1.mp hc
    omega
  exact True.intro

lemma pass_valid (s d : ℕ) (p f r : Bool) (e : ℕ → Bool → Tree) (endBit : s+d ≤ n)
    (exits : ∀ j < 2^d, ∀ q, (e j q).valid n h) : (pass s p f r d e).valid n h := by
  induction d generalizing s p e with
  | zero => exact exits 0 (by decide) p
  | succ d ih =>
    rw [pass,valid]
    refine ⟨(show s < n by omega),?_⟩
    intro b
    have bound (j : ℕ) (hj : j < 2^d) : gain b d + j < 2^(d+1) := by
      rw [pow_succ]
      unfold gain
      split <;> omega
    have child := ih (s+1) (p ^^ b) (fun j q => e (gain b d+j) q) (by omega)
      (fun j hj => exits _ (bound j hj))
    split
    · exact skip_valid (show s < n by omega) child
    exact child

lemma discard_valid {s t : ℕ} {u : Tree} (endBit : s+t ≤ n) (hu : u.valid n h) :
    (discard s t u).valid n h := by
  induction t generalizing s with
  | zero => exact hu
  | succ t ih =>
    rw [discard]
    exact skip_valid (show s < n by omega)
      (skip_valid (show s < n by omega) (ih (s := s+1) (by omega)))

lemma block_valid (s l : ℕ) (ds : List ℕ) (endBit : s+ds.sum ≤ n)
    (endCell : l+2^ds.sum ≤ h) : (block h s l ds).valid n h := by
  induction ds generalizing s l with
  | nil =>
    rw [block,valid]
    simp only [List.sum_nil,pow_zero] at endCell
    exact ⟨endCell,fun _ => finish_valid _ _⟩
  | cons d ds ih =>
    rw [List.sum_cons] at endBit
    rw [List.sum_cons,pow_add] at endCell
    have bound (j : ℕ) (hj : j < 2^d) : l + j*2^ds.sum + 2^ds.sum ≤ h := by
      have le := Nat.mul_le_mul_right (2^ds.sum) hj
      rw [Nat.succ_mul] at le
      omega
    have first : s+d ≤ n := by omega
    have rest : s+d+ds.sum ≤ n := by omega
    rw [block,branch,start]
    apply pass_valid _ _ _ _ _ _ first
    intro j hj p
    rw [down]
    apply scan_valid
    · intro c hc
      have hi := (List.mem_range'_1.mp (List.mem_reverse.mp hc)).2
      have := bound j hj
      exact hi.trans_le ((Nat.le_add_right _ _).trans this)
    rw [decoder,start]
    apply pass_valid _ _ _ _ _ _ first
    intro i hi q
    split
    · exact ih _ _ rest (bound i hi)
    rw [rescue]
    apply discard_valid rest
    exact pass_valid _ _ _ _ _ _ first (fun _ _ _ => finish_valid _ _)

theorem well_formed (ds : List ℕ) : (program ds).valid ds.sum (2^ds.sum) :=
  block_valid _ _ _ (by omega) (by omega)

#print axioms well_formed
end Tree
end Threshold
