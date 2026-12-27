import Std

/-!
The two child transcripts in the clique argument can answer adaptively.
Graphs below store both orders of every edge. The probabilistic argument
producing transcripts with the overlap property is external.
-/
namespace Splice

abbrev Rel (α : Type) := α → α → Prop

structure Log (α : Type) where
  pos : Rel α
  neg : Rel α

variable {α : Type} {left right : Log α} {f : α → Bool} {b h : Nat}

def merge (l r : Log α) : Log α :=
  ⟨fun x y => l.pos x y ∨ r.pos x y, fun x y => l.neg x y ∨ r.neg x y⟩

def mentions (t : Log α) (x : α) : Prop := ∃ y, t.pos x y ∨ t.neg x y

def Consistent (t : Log α) := ∀ x y, t.pos x y → ¬ t.neg x y

def Clique (g : Rel α) (s : List α) :=
  ∀ x ∈ s, ∀ y ∈ s, x ≠ y → g x y

def Small (g : Rel α) (h : Nat) :=
  ∀ s : List α, s.Nodup → Clique g s → s.length ≤ h

def Few (f : α → Bool) (b : Nat) :=
  ∀ s : List α, s.Nodup → (s.filter f).length ≤ b

structure Joint (l r : Log α) (f : α → Bool) : Prop where
  revL : ∀ x y, l.pos x y → l.pos y x
  revR : ∀ x y, r.pos x y → r.pos y x
  negL : ∀ x y, l.neg x y → l.neg y x
  negR : ∀ x y, r.neg x y → r.neg y x
  lr : ∀ x y, l.pos x y → mentions r x → f x = true
  rl : ∀ x y, r.pos x y → mentions l x → f x = true
  agree : ∀ x y, f x = true → f y = true →
    (l.pos x y → ¬ r.neg x y) ∧ (r.pos x y → ¬ l.neg x y)

theorem consistent_merge (j : Joint left right f)
    (l : Consistent left) (r : Consistent right) : Consistent (merge left right) := by
  intro x y pos neg
  rcases pos with u | v <;> rcases neg with p | q
  · exact l x y u p
  · have fx := j.lr x y u ⟨y, Or.inr q⟩
    have fy := j.lr y x (j.revL x y u) ⟨x, Or.inr (j.negR x y q)⟩
    exact (j.agree x y fx fy).1 u q
  · have fx := j.rl x y v ⟨y, Or.inr p⟩
    have fy := j.rl y x (j.revR x y v) ⟨x, Or.inr (j.negL x y p)⟩
    exact (j.agree x y fx fy).2 v p
  · exact r x y v q

theorem one_side (j : Joint left right f) (s : List α)
    (away : ∀ x ∈ s, f x = false) (cl : Clique (merge left right).pos s) :
    Clique left.pos s ∨ Clique right.pos s := by
  by_cases used : ∃ x ∈ s, ∃ y, left.pos x y
  · obtain ⟨x, hx, y, edge⟩ := used
    have touched : ∀ z ∈ s, ∃ u, left.pos z u := by
      intro z hz
      by_cases eq : z = x
      · subst z
        exact ⟨y, edge⟩
      rcases cl z hz x hx eq with a | a
      · exact ⟨x, a⟩
      · have := j.lr x y edge ⟨z, Or.inl (j.revR z x a)⟩
        simp [away x hx] at this
    left
    intro z hz v hv ne
    rcases cl z hz v hv ne with e | e
    · exact e
    obtain ⟨w, a⟩ := touched z hz
    have := j.lr z w a ⟨v, Or.inl e⟩
    simp [away z hz] at this
  · right
    intro x hx y hy ne
    exact (cl x hx y hy ne).resolve_left (fun e => used ⟨x, hx, y, e⟩)

theorem partition_count (s : List α) (p : α → Bool) :
    s.length = (s.filter p).length + (s.filter (fun x => !p x)).length := by
  induction s with
  | nil => rfl
  | cons x xs ih =>
    cases fx : p x <;> simp [List.filter, fx] <;> omega

theorem small_merge (j : Joint left right f) (few : Few f b)
    (l : Small left.pos h) (r : Small right.pos h) : Small (merge left right).pos (h+b) := by
  intro s ns cl
  let outside := s.filter (fun x => !f x)
  have out : ∀ x ∈ outside, f x = false := by
    intro x hx
    simpa using (List.mem_filter.mp hx).2
  have sub : ∀ x ∈ outside, x ∈ s := fun _ hx => (List.mem_filter.mp hx).1
  have rest := one_side j outside out
    (fun x hx y hy ne => cl x (sub x hx) y (sub y hy) ne)
  have small : outside.length ≤ h := rest.elim (l _ (ns.filter _)) (r _ (ns.filter _))
  have split : s.length = (s.filter f).length + outside.length := partition_count s f
  have := few s ns
  omega

theorem density_budget {s d w k g : Nat} (pos : 0 < s)
    (count : 2 * s * k ≤ 2 * s * (k - g) + 2*s + d*(w+2*s) + s*g)
    (coords : g ≤ k) : g ≤ 2 + d*(w+2*s) := by
  rw [Nat.mul_sub, Nat.mul_assoc, Nat.mul_assoc] at count
  have := Nat.mul_le_mul_left s coords
  have a : s * g ≤ 2 * s + d*(w+2*s) := by omega
  have bb := Nat.le_mul_of_pos_left (g-2) pos
  rw [Nat.mul_sub, Nat.mul_comm s 2] at bb
  omega

#print axioms consistent_merge
#print axioms small_merge
#print axioms density_budget
end Splice
