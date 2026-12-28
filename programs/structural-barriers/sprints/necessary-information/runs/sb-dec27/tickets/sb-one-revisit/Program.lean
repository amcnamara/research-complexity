import Rows

/-! Finite branching programs for lookup with an equality test. A topological
height witnesses acyclicity. The path assumptions only concern assignments. -/
namespace Revisit
open Tree

structure Program (W G : Type) where
  root : G
  gate : G → Bool ⊕ (W × (Bool → G))
  height : G → ℕ
  desc : ∀ g w f, gate g = .inr (w,f) → ∀ b, height (f b) < height g

namespace Program
variable {W G : Type} (P : Program W G)

noncomputable def expand (g : G) : Tree W Bool :=
  match _h : P.gate g with
  | .inl b => leaf b
  | .inr (w,f) => ask w fun b => expand (f b)
termination_by P.height g
decreasing_by exact P.desc g _ _ _h _

lemma child (g : G) (w : W) (f : Bool → Tree W Bool) (h : P.expand g = ask w f)
    (b : Bool) : ∃ a, P.expand a = f b := by
  rw [expand] at h
  split at h
  · contradiction
  · cases h
    exact ⟨_,rfl⟩

lemma closed {t : Tree W Bool} {y : W → Bool} {p u} (hit : Reaches y t p u)
    (named : ∃ g, P.expand g = t) : ∃ g, P.expand g = u := by
  induction hit with
  | here => exact named
  | @step w f _ _ _ ih =>
    obtain ⟨g,hg⟩ := named
    exact ih (P.child g w f hg (y w))

end Program

lemma length_split {A I : Type} (p : List (A ⊕ I)) :
    (cells p).length + p.countP Sum.isLeft = p.length := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    cases a <;> simp only [cells,List.length_cons,List.countP_cons,Sum.isLeft] <;>
      simp <;> omega

abbrev Addr (n : ℕ) := Fin n ⊕ Fin n
abbrev Index (n : ℕ) := Fin n → Bool
abbrev Input (n : ℕ) := Addr n ⊕ Index n

namespace Program
variable {n : ℕ} {G : Type} (P : Program (Input n) G)

noncomputable def tests (y : Input n → Bool) := (P.expand P.root).wires y

/-- The first two summands are the address bits. Table coordinates are
indexed by bit strings. Only the wire sequence induced by y is constrained. -/
structure Budget : Prop where
  addr : ∀ y (a : Addr n), .inl a ∈ P.tests y
  bound : ∀ y, (P.tests y).countP Sum.isLeft ≤ 2*n+1
  table : ∀ y (i : Index n), (cells (P.tests y)).count i = 1

lemma addr_card : Fintype.card (Addr n) = 2*n := by
  simp [Addr,two_mul]

lemma table_card : Fintype.card (Index n) = 2^n := by
  simp [Index,Fintype.card_fun]

lemma legal (B : P.Budget) : Legal (P.expand P.root) (Sum.inr : Index n → Input n) := by
  have cv (y : Input n → Bool) (i : Index n) : i ∈ cells (P.tests y) :=
    List.count_pos_iff.mp (by rw [B.table]; exact Nat.zero_lt_one)
  refine ⟨?_,?_,?_⟩
  · intro y w
    cases w with
    | inl a => exact B.addr y a
    | inr i => exact (mem_cells _ i).mp (cv y i)
  · intro y
    have nd : (cells (P.tests y)).Nodup :=
      List.nodup_iff_count_le_one.mpr fun i => by rw [B.table]
    have num := List.toFinset_card_of_nodup nd
    rw [Finset.eq_univ_of_forall (fun i => List.mem_toFinset.mpr (cv y i)),Finset.card_univ] at num
    change (P.tests y).length ≤ Fintype.card (Addr n ⊕ Index n) + 1
    rw [Fintype.card_sum,addr_card]
    have := length_split (P.tests y)
    have := B.bound y
    omega
  intro y i
  have h := B.table y i
  rw [count_cells] at h
  exact h

def Exact : Prop :=
  ∀ (x i : Index n) (v : Table (Index n)),
    (P.expand P.root).result (Sum.elim (Sum.elim x i) v) = if x = i then v i else false

theorem lower [Fintype G] (B : P.Budget) (ok : P.Exact) :
    n * 2^n ≤ 1352 * Fintype.card G := by
  let M : Model (Addr n) (Index n) G := {
    top := P.expand P.root
    suffix := P.expand
    address := fun i => Sum.elim i i
    closed := fun _ _ _ h => P.closed h ⟨_,rfl⟩
    legal := P.legal B
    correct := fun i x => (ok i i x).trans (if_pos rfl)
  }
  exact M.lower n addr_card table_card

#print axioms expand
#print axioms closed
#print axioms legal
#print axioms lower
end Program
end Revisit
