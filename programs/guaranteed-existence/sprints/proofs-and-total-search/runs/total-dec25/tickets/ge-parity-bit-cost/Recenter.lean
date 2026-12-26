import Decoder

/-! Move the initially observed tag to the origin for each decoder
separately. Reindex the target sum back to one common input space. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t r n : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}
abbrev View (t : ℕ) := Fin t → Pair
abbrev Problem (t : ℕ) (E : Type) [AddCommGroup E] [Module K E] := Input t E × View t
abbrev Decoder (P : Cuts t E) (n r : ℕ) := View t → Tree P E n r

def offset (P : Cuts t E) (w : E) (x : Problem t E) := x.2 + reply P w x.1
def good (P : Cuts t E) (ok : Rule t E) (x : Problem t E) (w : E) :=
  ∀ i, ok w i (offset P w x i)
def answer (w : E) (H : Decoder P n r) (x : Problem t E) :=
  w + output (H (offset P w x)) x.1
def relative (ok : Rule t E) (w : E) (u : View t) : Rule t E :=
  fun d i c => ok (w+d) i (u i+c)

omit [Finite E] in
theorem change_rule {x : Problem t E} {w d : E} :
    good P ok x (w+d) ↔ Valid P (relative ok w (offset P w x)) x.1 d := by
  simp [good,offset,reply,Valid,relative,add_assoc]

theorem count_full {X : Type} [Fintype X] :
    mass (fun _ : X => True) = (Fintype.card X : ℝ) := by simp [mass,bit]

theorem change_view (P : Cuts t E) (w : E) (F : View t → Input t E → Prop) :
    mass (fun x => F (offset P w x) x.1) = ∑ u, mass (F u) := by
  unfold mass
  rw [Fintype.sum_prod_type,sum_comm (s := (univ : Finset (View t)))]
  apply sum_congr rfl
  intro B _
  exact Equiv.sum_comp (Equiv.addRight (reply P w B)) (fun u => bit (F u B))

theorem average (P : Cuts t E) (w : E) (F : View t → Input t E → Prop) (c : ℝ)
    (h : ∀ u, mass (F u) ≤ c * Fintype.card (Input t E)) :
    mass (fun x => F (offset P w x) x.1) ≤ c * Fintype.card (Problem t E) := by
  rw [change_view]
  refine (sum_le_card_nsmul univ (fun u => mass (F u)) _ (fun u _ => h u)).trans ?_
  rw [card_univ,nsmul_eq_mul,Fintype.card_prod,Nat.cast_mul]
  exact le_of_eq (by ring)

theorem other_answer (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (w : E) (H : Decoder P n r) :
    mass (fun x => answer w H x ≠ w ∧ good P ok x (answer w H x)) ≤
      cost t r n 0 * Fintype.card (Problem t E) := by
  let F (u) := outside P (relative ok w u) ⊥ (output (H u))
  refine le_trans (mono (B := fun x => F (offset P w x) x.1) ?_) (average P w F _ ?_)
  · rintro x ⟨ne,g⟩
    refine ⟨?_,change_rule.mp g⟩
    intro zero
    change output (H (offset P w x)) x.1 = 0 at zero
    exact ne (by unfold answer; rw [zero,add_zero])
  intro u
  have misses (v : E) (i) : ∃ c, ¬ relative ok w u v i c := by
    obtain ⟨c,no⟩ := miss (w+v) i
    exact ⟨c-u i,by simpa [relative] using no⟩
  have stable : Stable P ⊥ ∅ (fun _ => True) := fun _ _ _ _ => Iff.rfl
  have b := tree_bound sep misses (H u) stable (h := 0) (r := r) (by simp) (by simp)
  rw [count_full] at b
  simpa only [true_and,F] using b

theorem initial (P : Cuts t E) (miss : ∀ v i, ∃ c, ¬ ok v i c) (w : E) :
    mass (fun x => good P ok x w) ≤ (3/4)^t * Fintype.card (Problem t E) := by
  let valid (u : View t) := ∀ i, ok w i (u i)
  have shift (i : Fin t) (_ : i ∈ (univ : Finset (Fin t))) (c : Pair) :
      ∃ y : View t, ∀ x : View t, (True ↔ True) ∧ (x+y) i = x i + c ∧
        ∀ j ∈ (univ : Finset (Fin t)), j ≠ i → (x+y) j = x j := by
    refine ⟨fun j => if j = i then c else 0,fun x => ⟨Iff.rfl,by simp,?_⟩⟩
    intro j _ ne; simp [ne]
  have bound : mass valid ≤ (3/4)^t * Fintype.card (View t) := by
    have h := independent (fun _ : View t => True) (fun x i => x i) (ok w) (miss w) univ shift
    have total : (∑ _x : View t, bit True) = (Fintype.card (View t) : ℝ) := count_full
    simpa only [mass,valid,true_and,mem_univ,forall_const,card_univ,Fintype.card_fin,total] using h
  have eq := change_view P w (fun u _ => valid u)
  change mass (fun x => valid (offset P w x)) ≤ _
  rw [eq]
  have e (u) : mass (fun _ : Input t E => valid u) =
      bit (valid u) * (Fintype.card (Input t E) : ℝ) := by simp [mass,mul_comm]
  simp_rw [e]
  rw [← sum_mul,Fintype.card_prod,Nat.cast_mul,mul_comm (Fintype.card (Input t E) : ℝ),
    ← mul_assoc]
  exact mul_le_mul_of_nonneg_right bound (by positivity)

#print axioms NameBits.other_answer
#print axioms NameBits.initial
end
end NameBits
