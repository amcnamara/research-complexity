import Std.Tactic

/- The first distinguishing site of two traces and its deterministic union bound.
   The topology is abstracted by the two order-preservation premises of Wired.
   Endpoint incidence counts remain separate combinatorial inputs. -/

namespace SignedCalls
open Classical

variable {I : Type}

abbrev Word (I : Type) := I → Prop
abbrev Target (I : Type) := Word I → Prop

structure Rails (I : Type) where
  p : Word I
  r : Word I

def Full (u : Rails I) : Prop := ∀ i, u.p i ∨ u.r i
def Clash (u : Rails I) : Prop := ∃ i, u.p i ∧ u.r i
def Exact (u : Rails I) : Prop := Full u ∧ ¬Clash u
def Ordered (u v : Rails I) : Prop :=
  (∀ i, u.p i → v.p i) ∧ (∀ i, u.r i → v.r i)

-- Off exact rails the two guarded signs have fixed values.
def pos (f : Target I) (u : Rails I) := Clash u ∨ Full u ∧ f u.p
def neg (f : Target I) (u : Rails I) := Full u ∧ (Clash u ∨ ¬f u.p)
def Drop (f g : Target I) (u v : Rails I) :=
  (pos f u ∧ ¬pos g v) ∨ (neg f u ∧ ¬neg g v)

theorem sameWord {u v : Rails I} (ord : Ordered u v) (a : Full u) (b : ¬Clash v) :
    u = v := by
  have hp : u.p = v.p := by
    funext i
    apply propext
    exact ⟨ord.1 i, fun hv => (a i).resolve_right fun hr => b ⟨i, hv, ord.2 i hr⟩⟩
  have hr : u.r = v.r := by
    funext i
    apply propext
    exact ⟨ord.2 i, fun hv => (a i).resolve_left fun h => b ⟨i, ord.1 i h, hv⟩⟩
  cases u
  cases v
  simp_all

theorem distinguish {u v : Rails I} {f g : Target I} (ord : Ordered u v)
    (dom : ∀ z, g z → f z) (loss : Drop f g u v) :
    u = v ∧ Exact u ∧ f u.p ∧ ¬g u.p := by
  have clash : Clash u → Clash v := by
    rintro ⟨i, a, b⟩
    exact ⟨i, ord.1 i a, ord.2 i b⟩
  have full : Full u → Full v := fun a i => (a i).imp (ord.1 i) (ord.2 i)
  rcases loss with ⟨ha, hb⟩ | ⟨⟨ha, hn⟩, hb⟩
  · have no : ¬Clash v := fun h => hb (.inl h)
    have nu : ¬Clash u := fun h => no (clash h)
    obtain ⟨hf, h⟩ := Or.resolve_left ha nu
    have e := sameWord ord hf no
    subst v
    exact ⟨rfl, ⟨hf, nu⟩, h, fun hg => hb (.inr ⟨hf, hg⟩)⟩
  · have no : ¬Clash v := fun h => hb ⟨full ha, .inl h⟩
    have e := sameWord ord ha no
    subst v
    have nf := hn.resolve_left no
    exact False.elim (hb ⟨ha, .inr fun h => nf (dom _ h)⟩)

structure Trace (I : Type) where
  ask : Nat → Rails I
  out : Prop

-- For comparable inputs, monotone wiring preserves order if no earlier sign fell.
def Wired (q : Nat) (f g : Target I) (l r : Trace I) : Prop :=
  (∀ j, j < q → (∀ i, i < j → ¬Drop f g (l.ask i) (r.ask i)) →
    Ordered (l.ask j) (r.ask j)) ∧
  ((∀ i, i < q → ¬Drop f g (l.ask i) (r.ask i)) → l.out → r.out)

theorem firstDrop {q : Nat} {f g : Target I} {l r : Trace I}
    (w : Wired q f g l r) (dom : ∀ z, g z → f z) (yes : l.out) (no : ¬r.out) :
    ∃ j, j < q ∧ l.ask j = r.ask j ∧ Exact (l.ask j) ∧
      f (l.ask j).p ∧ ¬g (l.ask j).p := by
  apply Classical.byContradiction
  intro bad
  apply no
  refine w.2 ?_ yes
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi hdrop
    have ord := w.1 i hi (fun j hj => ih j hj (Nat.lt_trans hj hi))
    exact bad ⟨i, hi, distinguish ord dom hdrop⟩

variable {A B E : Type}

noncomputable def hits (xs : List E) (p : E → Prop) :=
  (xs.filter fun e => decide (p e)).length

private theorem merge (xs : List E) (p a b : E → Prop)
    (h : ∀ x ∈ xs, p x → a x ∨ b x) : hits xs p ≤ hits xs a + hits xs b := by
  induction xs with
  | nil => simp [hits]
  | cons x xs ih =>
    specialize ih (fun y hy => h y (.tail _ hy))
    specialize h x (.head _)
    simp only [hits, List.filter_cons, decide_eq_true_eq] at *
    by_cases hp : p x <;> by_cases ha : a x <;> by_cases hb : b x <;>
      simp_all only [hp, ha, hb, if_true, if_false, List.length_cons, or_self, imp_false, not_true_eq_false] <;> omega

private theorem total (xs : List E) (q cap : Nat) (p : Nat → E → Prop)
    (h : ∀ i, i < q → hits xs (p i) ≤ cap) :
    hits xs (fun e => ∃ i, i < q ∧ p i e) ≤ q * cap := by
  induction q with
  | zero => simp [hits]
  | succ q ih =>
    specialize ih (fun i hi => h i (by omega))
    have hs := h q (by omega)
    have hu := merge xs (fun e => ∃ i, i < q+1 ∧ p i e)
      (fun e => ∃ i, i < q ∧ p i e) (p q) (by
        rintro e _ ⟨i, hi, he⟩
        by_cases v : i = q
        · exact .inr (v ▸ he)
        · exact .inl ⟨i, by omega, he⟩)
    rw [Nat.succ_mul]
    exact Nat.le_trans hu (Nat.add_le_add ih hs)

/-- The light charge reads the right endpoint's query and the heavy charge
    the left endpoint's query. The two caps are per-site counts on incidences. -/
theorem incidenceBound (edges : List (A × B)) (q c d : Nat)
    (f : A → Target I) (g : B → Target I) (l : A → Trace I) (r : B → Trace I)
    (light : A → Word I → Prop) (heavy : B → Word I → Prop)
    (w : ∀ e ∈ edges, Wired q (f e.1) (g e.2) (l e.1) (r e.2))
    (dom : ∀ e ∈ edges, ∀ z, g e.2 z → f e.1 z)
    (locate : ∀ e ∈ edges, ∀ z, f e.1 z → ¬g e.2 z → light e.1 z ∨ heavy e.2 z)
    (lo : ∀ j, j < q → hits edges (fun e => light e.1 ((r e.2).ask j).p) ≤ c)
    (hi : ∀ j, j < q → hits edges (fun e => heavy e.2 ((l e.1).ask j).p) ≤ d) :
    hits edges (fun e => (l e.1).out ∧ ¬(r e.2).out) ≤ q * (c+d) := by
  let a := fun (j : Nat) (e : A × B) => light e.1 ((r e.2).ask j).p
  let b := fun (j : Nat) (e : A × B) => heavy e.2 ((l e.1).ask j).p
  apply Nat.le_trans (merge edges _ (fun e => ∃ j, j < q ∧ a j e)
    (fun e => ∃ j, j < q ∧ b j e) ?_)
  · rw [Nat.mul_add]
    exact Nat.add_le_add (total edges q c a lo) (total edges q d b hi)
  · rintro e he ⟨yes, no⟩
    obtain ⟨j, hj, eq, _, hf, hg⟩ := firstDrop (w e he) (dom e he) yes no
    rcases locate e he _ hf hg with hl | hh
    · rw [eq] at hl
      exact .inl ⟨j, hj, hl⟩
    · exact .inr ⟨j, hj, hh⟩

#print axioms firstDrop
#print axioms incidenceBound

end SignedCalls
