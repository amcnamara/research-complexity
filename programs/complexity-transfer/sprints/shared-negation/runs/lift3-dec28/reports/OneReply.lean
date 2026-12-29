import Mathlib.Tactic

/- Only the desired data coordinate and the sender's label cross an addition.
   Source space V includes the auxiliary variables of this particular list. -/
namespace LiftThree.OneReply

variable {V R K B : Type*} [AddCommGroup V] [AddCommGroup R]
    [AddCommGroup K] [AddCommGroup B]
variable (E : V →+ R) (H : V →+ K) (b : V →+ B)

def entry (r : R) (a : K) (z : B) : Prop :=
  ∃ v, E v = r ∧ H v = a ∧ b v = z

def pairSum (S T : K → B → Prop) (a : K) (z : B) : Prop :=
  ∃ a₁ z₁ a₂ z₂, S a₁ z₁ ∧ T a₂ z₂ ∧ a₁ + a₂ = a ∧ z₁ + z₂ = z

theorem addSafe {r t : R} {S T : K → B → Prop}
    (left : ∀ a z, S a z → entry E H b r a z)
    (right : ∀ a z, T a z → entry E H b t a z) {a : K} {z : B}
    (h : pairSum S T a z) : entry E H b (r+t) a z := by
  obtain ⟨a₁,z₁,a₂,z₂,h₁,h₂,rfl,rfl⟩ := h
  obtain ⟨v,hv,ha,hz⟩ := left a₁ z₁ h₁
  obtain ⟨w,hw,hc,hy⟩ := right a₂ z₂ h₂
  exact ⟨v+w, by rw [map_add,hv,hw], by rw [map_add,ha,hc], by rw [map_add,hz,hy]⟩

theorem addExact {r t : R} (supply : ∃ w, E w = t) (a : K) (z : B) :
    pairSum (entry E H b r) (entry E H b t) a z ↔ entry E H b (r+t) a z := by
  constructor
  · exact addSafe E H b (fun _ _ h => h) (fun _ _ h => h)
  · rintro ⟨v,hv,rfl,rfl⟩
    obtain ⟨w,hw⟩ := supply
    exact ⟨H (v-w), b (v-w), H w, b w,
      ⟨v-w, by rw [map_sub,hv,hw,add_sub_cancel_right], rfl, rfl⟩,
      ⟨w,hw,rfl,rfl⟩, by rw [map_sub, sub_add_cancel], by rw [map_sub, sub_add_cancel]⟩

/-- A label tested at the correct right side already fixes the requested bit. -/
theorem reply {r : R} {v : V} (actual : E v = r)
    (good : ∀ x, E x = 0 → H x = 0 → x = 0) {z : B}
    (flag : entry E H b r (H v) z) : z = b v := by
  obtain ⟨w,hw,hk,hz⟩ := flag
  have eq := good (w-v) (by rw [map_sub,hw,actual,sub_self])
                          (by rw [map_sub,hk,sub_self])
  rw [sub_eq_zero.mp eq] at hz
  exact hz.symm

theorem exactReply {r : R} {v : V} (actual : E v = r)
    (good : ∀ x, E x = 0 → H x = 0 → x = 0) (z : B) :
    entry E H b r (H v) z ↔ z = b v :=
  ⟨reply E H b actual good, fun h => ⟨v,actual,rfl,h.symm⟩⟩

/-- Taking the affine hull of the sum flags cannot leave a true projection.
    Here sep gives the separating binary forms for that projection. -/
theorem hullSafe {r : R} {S : K → B → Prop}
    (safe : ∀ a z, S a z → entry E H b r a z)
    (sep : ∀ a z, ¬ entry E H b r a z →
      ∃ f : K × B →+ ZMod 2, ∀ c y, entry E H b r c y → f (c,y) ≠ f (a,z))
    {a : K} {z : B}
    (h : ∀ f : K × B →+ ZMod 2, ∃ c y, S c y ∧ f (c,y) = f (a,z)) :
    entry E H b r a z := by
  by_contra bad
  obtain ⟨f,hf⟩ := sep _ _ bad
  obtain ⟨c,y,hcy,eq⟩ := h f
  exact hf c y (safe c y hcy) eq

#print axioms addSafe
#print axioms addExact
#print axioms reply
#print axioms exactReply
#print axioms hullSafe
end LiftThree.OneReply
