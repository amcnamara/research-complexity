import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- A physical bank retains its wires under each of the three paid gates.
   Even rows sharing all but one pattern may reuse the same tests. -/
namespace Batch
abbrev Row (n : ℕ) := Fin n → Bool
abbrev Wire (n : ℕ) := Row n → Prop
abbrev Bank (n : ℕ) := Wire n → Prop
variable {n t k : ℕ} {U : Bank n}

def raw (i : Fin n) : Wire n := fun x => x i = true
def add (W : Bank n) (f : Wire n) : Bank n := fun g => g = f ∨ W g
def LEb (W V : Bank n) := ∀ g, W g → V g

inductive Net (n : ℕ) : ℕ → Bank n → Prop
  | start : Net n 0 (fun f => f = (fun _ => True) ∨ f = (fun _ => False) ∨ ∃ i, f = raw i)
  | conj {k W a b} (d : Net n k W) (ha : W a) (hb : W b) :
      Net n (k+1) (add W (fun x => a x ∧ b x))
  | disj {k W a b} (d : Net n k W) (ha : W a) (hb : W b) :
      Net n (k+1) (add W (fun x => a x ∨ b x))
  | neg {k W a} (d : Net n k W) (ha : W a) :
      Net n (k+1) (add W (fun x => ¬a x))

theorem inputs (d : Net n k U) :
    U (fun _ => True) ∧ U (fun _ => False) ∧ ∀ i, U (raw i) := by
  induction d with
  | start => exact ⟨.inl rfl, .inr (.inl rfl), fun i => .inr (.inr ⟨i,rfl⟩)⟩
  | conj _ _ _ ih | disj _ _ _ ih | neg _ _ ih =>
    exact ⟨.inr ih.1, .inr ih.2.1, fun i => .inr (ih.2.2 i)⟩

def reduce {ι : Type} (sign : Bool) (s : Finset ι) (f : ι → Wire n) : Wire n :=
  fun x => if sign then ∀ i ∈ s, f i x else ∃ i ∈ s, f i x

theorem fold {ι : Type} (s : Finset ι) (f : ι → Wire n) (sign : Bool)
    (d : Net n k U) (hf : ∀ i ∈ s, U (f i)) :
    ∃ V, Net n (k+s.card) V ∧ LEb U V ∧ V (reduce sign s f) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp only [Finset.card_empty, Nat.add_zero]
    refine ⟨U,d,fun _ h => h,?_⟩
    cases sign
    · unfold reduce
      simpa using (inputs d).2.1
    · unfold reduce
      simpa using (inputs d).1
  | @insert i s hi ih =>
    obtain ⟨V,dv,uv,old⟩ := ih (fun j hj => hf j (Finset.mem_insert_of_mem hj))
    have a := uv _ (hf i (Finset.mem_insert_self _ _))
    rw [Finset.card_insert_of_not_mem hi, ← Nat.add_assoc]
    cases sign
    · refine ⟨_, dv.disj a old, fun _ h => .inr (uv _ h), Or.inl ?_⟩
      funext x
      simp [reduce, Finset.exists_mem_insert]
    · refine ⟨_, dv.conj a old, fun _ h => .inr (uv _ h), Or.inl ?_⟩
      funext x
      simp [reduce]

def test (s : Finset (Fin n)) (b : Bool) : Wire n := fun x => ∀ i ∈ s, x i = b

theorem pair (s : Finset (Fin n)) (d : Net n k U) :
    ∃ V, Net n (k+2*s.card+1) V ∧ LEb U V ∧ ∀ b, V (test s b) := by
  obtain ⟨V,dv,uv,p⟩ := fold s raw true d (fun i _ => (inputs d).2.2 i)
  obtain ⟨W,dw,vw,q⟩ := fold s raw false dv (fun i _ => (inputs dv).2.2 i)
  rw [Nat.two_mul, ← Nat.add_assoc]
  refine ⟨_,dw.neg q,fun _ h => .inr (vw _ (uv _ h)),?_⟩
  intro b
  cases b
  · apply Or.inl
    funext x
    simp [test, reduce, raw]
  · exact Or.inr (vw _ p)

def block (X : Fin t → Row n) (p : Row t) : Finset (Fin n) :=
  Finset.univ.filter fun i => (fun j => X j i) = p

theorem regroup (X : Fin t → Row n) (j : Fin t) :
    reduce true Finset.univ (fun p => test (block X p) (p j)) = (fun x => x = X j) := by
  funext x
  simp only [reduce, ↓reduceIte, Finset.mem_univ, forall_const, test, block,
    Finset.mem_filter, true_and]
  apply propext
  constructor
  · intro h
    funext i
    exact h (fun a => X a i) i rfl
  · rintro rfl p i rfl
    rfl

theorem layers (X : Fin t → Row n) (P : Finset (Row t)) :
    ∃ V, Net n (2*(∑ p ∈ P, (block X p).card)+P.card) V ∧
      ∀ p ∈ P, ∀ b, V (test (block X p) b) := by
  induction P using Finset.induction_on with
  | empty => simp; exact ⟨_,Net.start⟩
  | @insert p P hp ih =>
    obtain ⟨U,d,h⟩ := ih
    obtain ⟨V,dv,uv,both⟩ := pair (block X p) d
    rw [Finset.sum_insert hp, Finset.card_insert_of_not_mem hp]
    refine ⟨V,?_,?_⟩
    · convert dv using 1
      omega
    · intro q hq b
      rcases Finset.mem_insert.mp hq with rfl | mem
      · exact both b
      · exact uv _ (h _ mem b)

theorem points (X : Fin t → Row n) (J : Finset (Fin t)) (d : Net n k U)
    (all : ∀ p b, U (test (block X p) b)) :
    ∃ V, Net n (k+J.card*2^t) V ∧ LEb U V ∧ ∀ j ∈ J, V (fun x => x = X j) := by
  induction J using Finset.induction_on with
  | empty => exact ⟨U, by simpa using d, fun _ h => h, by simp⟩
  | @insert j J hj ih =>
    obtain ⟨V,dv,uv,h⟩ := ih
    obtain ⟨W,dw,vw,now⟩ := fold Finset.univ (fun p : Row t => test (block X p) (p j))
      true dv (fun p _ => uv _ (all _ _))
    rw [regroup] at now
    rw [Finset.card_insert_of_not_mem hj, Nat.succ_mul, ← Nat.add_assoc]
    refine ⟨W,?_,fun _ hw => vw _ (uv _ hw),?_⟩
    · simpa [Row, Fintype.card_fun] using dw
    · intro i hi
      rcases Finset.mem_insert.mp hi with rfl | mem
      · exact now
      · exact vw _ (h _ mem)

theorem batch (X : Fin t → Row n) :
    ∃ V, Net n (2*n+2^t+t*2^t) V ∧ ∀ j, V (fun x => x = X j) := by
  obtain ⟨U,d,h⟩ := layers X Finset.univ
  have count : (∑ p : Row t, (block X p).card) = n := by
    have f : (Finset.univ : Finset (Fin n)).toSet.MapsTo
        (fun i j => X j i) (Finset.univ : Finset (Row t)) := fun _ _ => Finset.mem_univ _
    simpa [block] using (Finset.card_eq_sum_card_fiberwise f).symm
  rw [count] at d
  obtain ⟨V,dv,_,all⟩ := points X Finset.univ d (fun p => h p (Finset.mem_univ p))
  exact ⟨V, by simpa [Row,Fintype.card_fun] using dv, fun i => all i (Finset.mem_univ _)⟩

#print axioms regroup
#print axioms batch
end Batch
