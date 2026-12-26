import Std

/- Extracting a rectangle from stagewise coverage of a hidden collection.
   Use a duplicate-free alphabet when interpreting lengths as set sizes. -/
namespace IsolationBatch

variable {α σ : Type}

private theorem filterUnion (A : List α) (p q : α → Bool) :
    (A.filter fun x => p x || q x).length ≤
      (A.filter p).length + (A.filter q).length := by
  induction A with
  | nil => simp
  | cons a A ih =>
    cases hp : p a <;> cases hq : q a <;>
      simp only [List.filter_cons, hp, hq, Bool.false_or, Bool.true_or,
        Bool.false_eq_true, if_false, if_true, List.length_cons] <;> omega

private theorem fiber (A : List α) (p : α → σ → Bool) (out : List σ)
    (hne : out ≠ []) :
    ∃ y ∈ out, (A.filter fun a => out.any (p a)).length ≤
      out.length * (A.filter fun a => p a y).length := by
  induction out with
  | nil => contradiction
  | cons x xs ih =>
    by_cases empty : xs = []
    · subst xs
      exact ⟨x, by simp, by simp⟩
    obtain ⟨y, hy, h⟩ := ih empty
    have hu := filterUnion A (fun a => p a x) (fun a => xs.any (p a))
    simp only [List.any_cons, List.length_cons, Nat.succ_mul]
    by_cases le : (A.filter fun a => p a x).length ≤ (A.filter fun a => p a y).length
    · exact ⟨y, List.mem_cons_of_mem x hy, by omega⟩
    · have := Nat.mul_le_mul_left xs.length (Nat.le_of_not_ge le)
      exact ⟨x, List.mem_cons_self, by omega⟩

/-- One step. The right side may depend on the current hidden state. -/
structure Stage (α σ : Type) where
  bound : Nat
  ok : σ → α → σ → Bool

/-- At least half the seeds allow a transition to one of at most 'bound'
    successor states, each of which has the same property for later steps. -/
inductive Ready (A : List α) : σ → List (Stage α σ) → Prop where
  | stop (s) : Ready A s []
  | step (s) (p : Stage α σ) (ps) (out : List σ)
      (small : out.length ≤ p.bound)
      (many : A.length ≤ 2 * (A.filter fun a => out.any (p.ok s a)).length)
      (later : ∀ y ∈ out, Ready A y ps) : Ready A s (p :: ps)

def Large (n : Nat) : List (Stage α σ) → List (List α) → Prop
  | [], [] => True
  | p :: ps, L :: Ls => n ≤ 2 * (p.bound * L.length) ∧ Large n ps Ls
  | _, _ => False

def InBox : List (List α) → List α → Prop
  | [], [] => True
  | L :: Ls, a :: as => a ∈ L ∧ InBox Ls as
  | _, _ => False

def Follows : σ → List (Stage α σ) → List α → Prop
  | _, [], [] => True
  | s, p :: ps, a :: as => ∃ y, p.ok s a y = true ∧ Follows y ps as
  | _, _, _ => False

/-- The box is chosen before quantifying over the sequence of seeds. -/
theorem rectangle {A : List α} (hA : 0 < A.length) {s : σ} {ps : List (Stage α σ)}
    (h : Ready A s ps) :
    ∃ box : List (List α), Large A.length ps box ∧
      (∀ L ∈ box, L.Sublist A) ∧ (∀ seq, InBox box seq → Follows s ps seq) := by
  induction h with
  | stop s =>
    refine ⟨[], trivial, by simp, ?_⟩
    intro seq
    cases seq <;> simp [InBox, Follows]
  | step s p ps out small many _ ih =>
    have ne : out ≠ [] := by
      intro e
      subst out
      have e0 : (A.filter fun _ => false) = [] := by
        induction A with
        | nil => rfl
        | cons _ _ ihA => simp [ihA]
      simp [e0] at many
      simp [many] at hA
    obtain ⟨y, hy, hf⟩ := fiber A (p.ok s) out ne
    obtain ⟨box, hb, sub, good⟩ := ih y hy
    let L := A.filter fun a => p.ok s a y
    have hL : A.length ≤ 2 * (p.bound * L.length) := by
      exact Nat.le_trans many (Nat.mul_le_mul_left 2 (Nat.le_trans hf (Nat.mul_le_mul_right _ small)))
    refine ⟨L :: box, ⟨hL, hb⟩, ?_, ?_⟩
    · intro K hk
      rcases List.mem_cons.mp hk with rfl | ht
      · exact List.filter_sublist
      · exact sub K ht
    · intro seq hs
      cases seq with
      | nil => exact False.elim hs
      | cons a rest =>
        change a ∈ L ∧ InBox box rest at hs
        exact ⟨y, (List.mem_filter.mp hs.1).2, good rest hs.2⟩

def loss : List (Stage α σ) → Nat
  | [] => 1
  | p :: ps => 2 * p.bound * loss ps

def volume : List (List α) → Nat
  | [] => 1
  | L :: Ls => L.length * volume Ls

theorem density {n : Nat} {ps : List (Stage α σ)} {box : List (List α)}
    (h : Large n ps box) :
    box.length = ps.length ∧ n ^ ps.length ≤ loss ps * volume box := by
  induction ps generalizing box with
  | nil =>
    cases box
    · simp [loss, volume]
    · contradiction
  | cons p ps ih =>
    cases box with
    | nil => contradiction
    | cons L Ls =>
      change n ≤ 2 * (p.bound * L.length) ∧ Large n ps Ls at h
      obtain ⟨h₁, h₂⟩ := ih h.2
      refine ⟨by simp [h₁], ?_⟩
      rw [List.length_cons, Nat.pow_succ]
      exact Nat.le_trans (Nat.mul_le_mul h₂ h.1) (by
        simp only [loss, volume]
        exact Nat.le_of_eq (by ac_rfl))

/-- A hitting set for ordinary fixed rectangles suffices. -/
theorem hit {A : List α} (hA : 0 < A.length) {s : σ} {ps : List (Stage α σ)}
    (h : Ready A s ps) {cost : Nat} (budget : loss ps ≤ cost)
    (H : List (List α))
    (hits : ∀ box : List (List α), box.length = ps.length → (∀ L ∈ box, L.Sublist A) →
      A.length ^ ps.length ≤ cost * volume box → ∃ seq ∈ H, InBox box seq) :
    ∃ seq ∈ H, Follows s ps seq := by
  obtain ⟨box, big, sub, good⟩ := rectangle hA h
  obtain ⟨len, vol⟩ := density big
  obtain ⟨seq, hseq, inside⟩ := hits box len sub
    (Nat.le_trans vol (Nat.mul_le_mul_right _ budget))
  exact ⟨seq, hseq, good seq inside⟩

#print axioms rectangle
#print axioms density
#print axioms hit

end IsolationBatch
