import Std

namespace Patterns

/- An edge is an element of E. Two edges are apart if neither of the two
   cross pairs is an edge of the original graph. -/
variable {E : Type}
def pack (apart : E → E → Prop) (mark : E → Prop) (es : List E) :=
  es.Pairwise apart ∧ ∀ e ∈ es, mark e

structure Rank (apart : E → E → Prop) (mark : E → Prop) (d : Nat) : Prop where
  attained : ∃ es, pack apart mark es ∧ es.length = d
  upper : ∀ es, pack apart mark es → es.length ≤ d

variable {apart : E → E → Prop} {G B : E → Prop} {U : Prop} {d t : Nat}

/-- No accepting join means any successful low-guard edge can enlarge
    a maximum pack of high-guard edges. Both packs use the same relation. -/
theorem compare (r : Rank apart G d) (s : Rank apart (fun e => G e ∨ B e) t)
    (cross : ∀ e e', B e → ¬G e → G e' → ¬apart e e' → U) :
    (U ∨ ∃ e, B e ∧ ¬G e) ↔ (U ∨ d < t) := by
  constructor
  · rintro (u | ⟨e,b,g⟩)
    · exact .inl u
    by_cases u : U
    · exact .inl u
    obtain ⟨es,⟨pw,good⟩,len⟩ := r.attained
    have h : pack apart (fun x => G x ∨ B x) (e::es) := by
      refine ⟨List.pairwise_cons.mpr ⟨?_,pw⟩,?_⟩
      · intro e' he'
        exact Classical.byContradiction (fun n => u (cross e e' b g (good _ he') n))
      intro v hv
      rcases List.mem_cons.mp hv with rfl | ht
      · exact .inr b
      · exact .inl (good _ ht)
    have up := s.upper _ h
    rw [List.length_cons,len] at up
    exact .inr up
  · rintro (u | lt)
    · exact .inl u
    apply Or.inr
    apply Classical.byContradiction
    intro no
    obtain ⟨es,⟨pw,good⟩,len⟩ := s.attained
    have up := r.upper es ⟨pw,fun e h => (good e h).elim id (fun b =>
      Classical.byContradiction fun g => no ⟨e,b,g⟩)⟩
    omega

/-- All odd cuts use only the two positive threshold lists and the join wire. -/
theorem oddCut {j : Nat} (r : Rank apart G d)
    (s : Rank apart (fun e => G e ∨ B e) t)
    (cross : ∀ e e', B e → ¬G e → G e' → ¬apart e e' → U) :
    (j < d ∨ (j = d ∧ (U ∨ ∃ e, B e ∧ ¬G e))) ↔
      (j+1 ≤ d ∨ (j ≤ d ∧ (U ∨ j+1 ≤ t))) := by
  rw [compare r s cross]
  by_cases h : U
  · simp only [h,true_or,and_true]
    omega
  · simp only [h,false_or]
    omega

/- The lower bound is abstracted from positive circuit cost. Values at
   indices at least k are ignored by the disjunction. Each new block starts
   at the bottom. A cheap odd cut cannot decide the new block exactly. -/
variable {X : Type}
def put (x : Nat → X) (i : Nat) (a : X) : Nat → X := fun j => if j = i then a else x j

def clean (k : Nat) (f : X → Prop) (bot : X) (i : Nat) (x : Nat → X) :=
  (∀ j, j < k → ¬f (x j)) ∧ ∀ j, i ≤ j → x j = bot

def win (k : Nat) (f : X → Prop) (x : Nat → X) := ∃ j, j < k ∧ f (x j)

def odd (k : Nat) (f : X → Prop) (R : (Nat → X) → Nat) (i : Nat) (x : Nat → X) :=
  i < R x ∨ (i = R x ∧ win k f x)

theorem forced {k : Nat} {f : X → Prop} {bot : X} (hb : ¬f bot)
    (R : (Nat → X) → Nat)
    (mono : ∀ x i a, x i = bot → R x ≤ R (put x i a))
    (hard : ∀ i, i < k → ∀ x, clean k f bot i x →
      ¬(∀ a, odd k f R i (put x i a) ↔ f a)) :
    ∃ x, ¬win k f x ∧ k ≤ R x := by
  have step : ∀ i, i ≤ k → ∃ x, clean k f bot i x ∧ i ≤ R x := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨fun _ => bot,⟨fun _ _ => hb,fun _ _ => rfl⟩,Nat.zero_le _⟩
    | succ i ih =>
      intro le
      obtain ⟨x,c,h⟩ := ih (by omega)
      have choose : ∃ a, ¬f a ∧ i < R (put x i a) := by
        apply Classical.byContradiction
        intro none
        apply hard i le x c
        intro a
        have up := mono x i a (c.2 i (Nat.le_refl _))
        constructor
        · rintro (gt | ⟨_,j,hj,hf⟩)
          · exact Classical.byContradiction (fun no => none ⟨a,no,gt⟩)
          · by_cases e : j = i
            · simpa [put,e] using hf
            · simp only [put,if_neg e] at hf
              exact False.elim (c.1 _ hj hf)
        · intro fa
          rcases Nat.lt_or_eq_of_le (Nat.le_trans h up) with g | e
          · exact .inl g
          · exact .inr ⟨e,i,le,by simpa [put] using fa⟩
      obtain ⟨a,n,g⟩ := choose
      refine ⟨put x i a,⟨?_,?_⟩,g⟩
      · intro j hj
        by_cases e : j = i
        · simpa [put,e] using n
        · simpa [put,e] using c.1 j hj
      · intro j hj
        simp only [put,if_neg (show j ≠ i by omega)]
        exact c.2 j (by omega)
  obtain ⟨x,c,g⟩ := step k (Nat.le_refl _)
  exact ⟨x,by rintro ⟨i,hi,h⟩; exact c.1 _ hi h,g⟩

#print axioms compare
#print axioms oddCut
#print axioms forced
end Patterns
